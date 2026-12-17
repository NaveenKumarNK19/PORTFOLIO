"""Low-token Gemini API client with pure-Python BM25 RAG and deterministic fallback."""

from __future__ import annotations

import math
import os
import re
from collections import Counter
from typing import Any

import streamlit as st

MAX_SESSION_CALLS = 20
DEFAULT_MODEL = "gemini-2.5-flash"


def _tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def retrieve_chunks(query: str, corpus: list[dict], top_k: int = 3) -> list[dict]:
    """Pure-Python BM25-style retriever (zero external ML deps, <5 MB RAM)."""
    q_tokens = _tokenize(query)
    if not q_tokens or not corpus:
        return corpus[:top_k]

    docs_tokens = [_tokenize(f"{c['title']} {c['text']}") for c in corpus]
    n_docs = len(docs_tokens)
    avg_dl = sum(len(d) for d in docs_tokens) / max(n_docs, 1)

    df: Counter[str] = Counter()
    for d in docs_tokens:
        for tok in set(d):
            df[tok] += 1

    k1, b = 1.5, 0.75
    scored: list[tuple[float, dict]] = []
    for chunk, d_toks in zip(corpus, docs_tokens):
        tf = Counter(d_toks)
        dl = len(d_toks)
        score = 0.0
        for q in q_tokens:
            if df[q] == 0:
                continue
            idf = math.log((n_docs - df[q] + 0.5) / (df[q] + 0.5) + 1.0)
            freq = tf[q]
            denom = freq + k1 * (1 - b + b * (dl / max(avg_dl, 1.0)))
            score += idf * ((freq * (k1 + 1)) / max(denom, 1e-9))
        scored.append((score, chunk))

    scored.sort(key=lambda x: x[0], reverse=True)
    best = [c for s, c in scored[:top_k] if s > 0]
    return best if best else corpus[:top_k]


def _get_api_key() -> str | None:
    try:
        key = st.secrets.get("GEMINI_API_KEY")
        if key and "your-" not in str(key).lower():
            return str(key).strip()
    except Exception:
        pass
    env_key = os.getenv("GEMINI_API_KEY")
    if env_key and "your-" not in env_key.lower():
        return env_key.strip()
    return None


def get_remaining_calls() -> int:
    used = st.session_state.get("gemini_calls", 0)
    return max(0, MAX_SESSION_CALLS - used)


@st.cache_data(ttl=3600, show_spinner=False)
def _cached_gemini_call(system_prompt: str, user_prompt: str, max_tokens: int) -> tuple[bool, str]:
    """Cached Gemini call so identical sample prompts use 0 extra tokens."""
    api_key = _get_api_key()
    if not api_key:
        return False, "NO_KEY"

    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=DEFAULT_MODEL,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                max_output_tokens=max_tokens,
                temperature=0.3,
            ),
        )
        text = (response.text or "").strip()
        if text:
            return True, text
        return False, "EMPTY_RESPONSE"
    except Exception as exc:
        return False, f"API_ERROR: {exc}"


def ask_gemini_low_token(
    system_prompt: str,
    user_prompt: str,
    fallback_text: str,
    max_tokens: int = 250,
) -> dict[str, Any]:
    """Run a token-guarded Gemini call with session cap and deterministic fallback."""
    if get_remaining_calls() <= 0:
        return {
            "text": fallback_text,
            "mode": "local_fallback",
            "note": "Session live-API cap (20/session) reached — showing instant local response.",
        }

    ok, result = _cached_gemini_call(system_prompt, user_prompt, max_tokens)
    if ok:
        st.session_state["gemini_calls"] = st.session_state.get("gemini_calls", 0) + 1
        return {"text": result, "mode": "gemini", "note": "Live Gemini (Free Tier, low-token)"}

    reason = (
        "Gemini API key not configured yet — showing instant local RAG fallback."
        if result == "NO_KEY"
        else "Gemini free-tier rate limit or network issue — showing instant local fallback."
    )
    return {"text": fallback_text, "mode": "local_fallback", "note": reason}


def answer_portfolio_rag(query: str, corpus: list[dict]) -> dict[str, Any]:
    """Answer recruiter questions using top-3 BM25 chunks + low-token Gemini."""
    top_chunks = retrieve_chunks(query, corpus, top_k=3)
    context_block = "\n\n".join(f"[{c['title']}]\n{c['text']}" for c in top_chunks)

    system_prompt = (
        "You are Naveen Kumar R's portfolio AI assistant. Answer concisely (3-5 sentences or bullet points) "
        "using ONLY the provided context. Highlight exact metrics and patent/journal status when relevant. "
        "If asked for contact info, provide naveenkumargr70@gmail.com and +91 80720 58115."
    )
    user_prompt = f"Context:\n{context_block}\n\nRecruiter Question: {query}"

    fallback_lines = [f"**Here is what I found in Naveen's portfolio:**"]
    for c in top_chunks:
        fallback_lines.append(f"- **{c['title']}**: {c['text']}")
    fallback_text = "\n".join(fallback_lines)

    res = ask_gemini_low_token(system_prompt, user_prompt, fallback_text, max_tokens=260)
    res["sources"] = [c["title"] for c in top_chunks]
    return res
