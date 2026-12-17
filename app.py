"""Main Streamlit Portfolio Application for Naveen Kumar R."""

from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

from data.portfolio_data import FLAGSHIP_PROJECTS, PROFILE, build_rag_corpus
from pages.project_views import (
    render_minor_project_page,
    render_sem2_dl_brain_page,
    render_sem2_genmlagent_page,
    render_sem3_adaptive_page,
    render_sem4_cnc_page,
    render_set_morphoqnet_page,
)
from services.email_sender import send_contact_email
from services.gemini_rag import answer_portfolio_rag
from styles import CUSTOM_CSS

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

ICON_MAIL = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>'
)
ICON_PHONE = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 '
    '19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 '
    '2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 '
    '12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'
)
ICON_PIN = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#38BDF8" '
    'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>'
)

st.set_page_config(
    page_title="Naveen Kumar R | AI/ML Research & Systems Engineer",
    page_icon=":material/neurology:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


@st.cache_data(show_spinner=False)
def _get_photo_data_uri(path_str: str) -> str | None:
    p = Path(path_str)
    if not p.exists():
        return None
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def page_overview() -> None:
    photo_uri = _get_photo_data_uri(str(ASSETS_DIR / "Naveen.jpg"))
    img_html = (
        f'<img src="{photo_uri}" alt="{PROFILE["name"]}" '
        f'style="width:180px;height:180px;object-fit:cover;object-position:center top;border-radius:16px;'
        f'border:1px solid rgba(56,189,248,0.35);flex-shrink:0;" />'
        if photo_uri
        else ""
    )
    st.markdown(
        f"""
        <div class="hero-card" style="display:flex;align-items:center;gap:1.75rem;flex-wrap:wrap;">
            {img_html}
            <div style="flex:1;min-width:260px;">
                <div class="status-pill"><span class="status-dot"></span>Available for AI/ML Research &amp; Engineering Roles</div>
                <h1 class="hero-title">{PROFILE['name']}</h1>
                <p class="hero-sub">{PROFILE['subheadline']}</p>
                <div class="chip-row" style="margin-top:0.95rem;">
                    <span class="chip icon-inline">{ICON_MAIL} {PROFILE['email']}</span>
                    <span class="chip icon-inline">{ICON_PHONE} {PROFILE['phone']}</span>
                    <span class="chip icon-inline">{ICON_PIN} {PROFILE['location']}</span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    m1, m2, m3, m4 = st.columns(4)
    kpis = [
        ("5", "Flagship AI Systems"),
        ("2", "Patents Filed / Pending"),
        ("2", "Journals Under Review"),
        ("0.1078 / 96.52%", "3D MRI Dice Loss / Acc"),
    ]
    for col, (val, lbl) in zip([m1, m2, m3, m4], kpis):
        with col:
            st.markdown(
                f"<div class='metric-box'><div class='metric-val'>{val}</div><div class='metric-lbl'>{lbl}</div></div>",
                unsafe_allow_html=True,
            )

    st.write("")
    st.divider()
    st.markdown("## Flagship AI & Research Systems")
    st.caption("Select any system in the left sidebar for interactive architecture diagrams, mathematical formulations, and benchmarks.")

    for row_start in range(0, len(FLAGSHIP_PROJECTS), 2):
        batch = FLAGSHIP_PROJECTS[row_start : row_start + 2]
        cols = st.columns(len(batch))
        for col, proj in zip(cols, batch):
            with col:
                badges = proj.get("badges") or [{"text": proj["status_badge"], "color": proj["status_color"]}]
                badges_html = " ".join(
                    f"<span class='badge badge-{b['color']}'>{b['text']}</span>" for b in badges
                )
                metrics_chips = "".join(
                    f"<span class='chip'>{m['label']}: {m['value']}</span>" for m in proj["metrics"][:3]
                )
                st.markdown(
                    f"""
                    <div class='bento-card'>
                        <div>{badges_html} <span class='chip'>{proj['semester']}</span></div>
                        <h4 style="margin-top:0.55rem;">{proj['title']}</h4>
                        <p>{proj['problem']}</p>
                        <div class='chip-row'>{metrics_chips}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.write("")
    st.divider()
    c_left, c_right = st.columns([1.35, 1])
    with c_left:
        st.markdown("### Technical Skills")
        for category, items in PROFILE["skills"].items():
            chips = "".join(f"<span class='chip'>{s}</span>" for s in items)
            st.markdown(
                f"<div class='bento-card'><h4>{category}</h4><div class='chip-row'>{chips}</div></div>",
                unsafe_allow_html=True,
            )

    with c_right:
        st.markdown("### Education")
        for edu in PROFILE["education"]:
            st.markdown(
                f"""
                <div class='bento-card'>
                    <span class='badge badge-cyan'>{edu['period']}</span>
                    <h4>{edu['institution']}</h4>
                    <p><strong>{edu['degree']}</strong><br>{edu['focus']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("### Certifications")
        for cert in PROFILE["certifications"]:
            st.markdown(
                f"""
                <div class='bento-card'>
                    <span class='badge badge-emerald'>{cert['period']}</span>
                    <h4>{cert['title']}</h4>
                    <p>{cert['issuer']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )


def _trigger_smart_autoscroll(slot: st.delta_generator.DeltaGenerator, seq: int) -> None:
    """Auto-scroll smoothly to latest answer; stops for this turn if user scrolls manually."""
    html_doc = f"""<!DOCTYPE html>
<html>
<body style="margin:0;padding:0;overflow:hidden;">
<div id="scroll-turn-{seq}"></div>
<script>
(function() {{
    const parentWin = window.parent;
    const doc = parentWin.document;
    const findScroller = () => {{
        const candidates = [
            doc.querySelector('[data-testid="stMain"]'),
            doc.querySelector('[data-testid="stAppViewContainer"]'),
            doc.querySelector('section.main'),
            doc.documentElement,
            doc.body
        ].filter(Boolean);
        let best = doc.documentElement;
        let maxOverflow = 0;
        for (const el of candidates) {{
            const overflow = el.scrollHeight - el.clientHeight;
            if (overflow > maxOverflow) {{
                maxOverflow = overflow;
                best = el;
            }}
        }}
        return best;
    }};

    let cancelled = false;
    const cancel = () => {{ cancelled = true; cleanup(); }};
    const onKey = (e) => {{
        if (['ArrowUp', 'PageUp', 'Home'].includes(e.key)) cancel();
    }};
    const cleanup = () => {{
        parentWin.removeEventListener('wheel', cancel);
        parentWin.removeEventListener('touchstart', cancel);
        doc.removeEventListener('wheel', cancel);
        doc.removeEventListener('touchstart', cancel);
        doc.removeEventListener('keydown', onKey);
    }};

    parentWin.addEventListener('wheel', cancel, {{ passive: true }});
    parentWin.addEventListener('touchstart', cancel, {{ passive: true }});
    doc.addEventListener('wheel', cancel, {{ passive: true }});
    doc.addEventListener('touchstart', cancel, {{ passive: true }});
    doc.addEventListener('keydown', onKey, {{ passive: true }});

    let steps = 0;
    const tick = () => {{
        if (cancelled || steps > 12) {{ cleanup(); return; }}
        const msgs = doc.querySelectorAll('[data-testid="stChatMessage"]');
        if (msgs.length > 0) {{
            msgs[msgs.length - 1].scrollIntoView({{ behavior: 'smooth', block: 'end' }});
        }}
        steps += 1;
        setTimeout(tick, 180);
    }};
    setTimeout(tick, 220);
}})();
</script>
</body>
</html>"""
    slot.iframe(html_doc, width="stretch", height=2)


def page_ask_ai() -> None:
    st.title("Ask Naveen's AI")
    st.caption("Ask anything about Naveen's projects, patents, architecture, or skills.")

    corpus = build_rag_corpus()
    if "rag_messages" not in st.session_state:
        st.session_state.rag_messages = [
            {
                "role": "assistant",
                "content": (
                    "Hi! I'm **Naveen's Portfolio Assistant**. Ask me about his **patent-pending systems** "
                    "(Adaptive Learning Platform, GenMLAgent), **CNC Fault Diagnosis (v5.0)**, "
                    "**MorphoQNet**, or his **3D Brain MRI** pipeline."
                ),
                "sources": [],
            }
        ]

    starters = [
        "Patent & journal-submitted projects?",
        "CNC Fault Diagnosis v5.0 metrics?",
        "Adaptive Learning Platform details?",
        "Naveen's skills & contact info?",
    ]
    clicked_prompt = None
    r1_cols = st.columns(2)
    for c, q in zip(r1_cols, starters[:2]):
        if c.button(q, width="stretch"):
            clicked_prompt = q
    r2_cols = st.columns(2)
    for c, q in zip(r2_cols, starters[2:]):
        if c.button(q, width="stretch"):
            clicked_prompt = q

    scroll_slot_a = st.empty()
    scroll_slot_b = st.empty()

    for msg in st.session_state.rag_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander("Retrieved Portfolio Sources", expanded=False):
                    for src in msg["sources"]:
                        st.markdown(f"- {src}")

    user_q = st.chat_input("Ask a question about Naveen Kumar R...") or clicked_prompt
    if user_q:
        st.session_state.rag_messages.append({"role": "user", "content": user_q, "sources": []})
        with st.chat_message("user"):
            st.markdown(user_q)

        with st.chat_message("assistant"):
            with st.spinner("Searching portfolio knowledge base..."):
                res = answer_portfolio_rag(user_q, corpus)
            st.markdown(res["text"])
            if res.get("sources"):
                with st.expander("Retrieved Portfolio Sources", expanded=False):
                    for src in res["sources"]:
                        st.markdown(f"- {src}")

        st.session_state.rag_messages.append({
            "role": "assistant",
            "content": res["text"],
            "sources": res.get("sources", []),
        })
        seq = st.session_state.get("scroll_seq", 0) + 1
        st.session_state["scroll_seq"] = seq
        target_slot = scroll_slot_a if (seq % 2 == 0) else scroll_slot_b
        _trigger_smart_autoscroll(target_slot, seq)


def page_resume_contact() -> None:
    st.title("Resume & Direct Contact")
    c_left, c_right = st.columns([1.15, 1.35])

    with c_left:
        st.markdown(
            f"""
            <div class='bento-card'>
                <h4>Contact Details</h4>
                <p>
                    <strong>Name:</strong> {PROFILE['name']}<br>
                    <strong>Email:</strong> <a href="mailto:{PROFILE['email']}" style="white-space:nowrap;">{PROFILE['email']}</a><br>
                    <strong>Phone:</strong> <span style="white-space:nowrap;">{PROFILE['phone']}</span><br>
                    <strong>GitHub:</strong> <a href="{PROFILE['github']}" target="_blank" style="white-space:nowrap;">NaveenKumarNK19</a><br>
                    <strong>Location:</strong> {PROFILE['location']}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        resume_path = ASSETS_DIR / "Naveen_Kumar_Resume.pdf"
        if resume_path.exists():
            st.download_button(
                label="Download Resume (PDF)",
                data=resume_path.read_bytes(),
                file_name="Naveen_Kumar_R_Resume.pdf",
                mime="application/pdf",
                width="stretch",
            )

    with c_right:
        st.markdown("### Send a Message")
        st.caption(f"Messages are delivered directly to {PROFILE['email']}.")
        with st.form("contact_form", clear_on_submit=True):
            name = st.text_input("Your Name *")
            email = st.text_input("Your Email *")
            subject = st.text_input("Subject", placeholder="AI/ML Role / Research Collaboration")
            body = st.text_area("Message *", height=130, placeholder="Write your message here...")
            submitted = st.form_submit_button("Send Message", width="stretch")
            if submitted:
                ok, status_msg = send_contact_email(name, email, subject, body)
                if ok:
                    st.success(status_msg)
                else:
                    st.warning(status_msg)


def main() -> None:
    pages = {
        "Portfolio": [
            st.Page(page_overview, title="Overview & Skills", icon=":material/home:", default=True, url_path="overview"),
            st.Page(page_ask_ai, title="Ask Naveen's AI", icon=":material/forum:", url_path="ask-ai"),
            st.Page(page_resume_contact, title="Resume & Contact", icon=":material/mail:", url_path="contact"),
        ],
        "Flagship Systems": [
            st.Page(render_sem4_cnc_page, title="CNC Fault Diagnosis (v5.0)", icon=":material/precision_manufacturing:", url_path="cnc-fault-diagnosis"),
            st.Page(render_sem3_adaptive_page, title="Adaptive Learning (Patent)", icon=":material/school:", url_path="adaptive-learning"),
            st.Page(render_sem2_genmlagent_page, title="GenMLAgent AutoML (Patent)", icon=":material/smart_toy:", url_path="genmlagent"),
            st.Page(render_sem2_dl_brain_page, title="3D Brain MRI Pipeline", icon=":material/neurology:", url_path="brain-mri"),
            st.Page(render_set_morphoqnet_page, title="MorphoQNet QDL (Journal)", icon=":material/science:", url_path="morphoqnet"),
        ],
        "Applied Projects": [
            st.Page(lambda: render_minor_project_page("minor_rural_doc"), title="Rural Clinic AI Doctor", icon=":material/stethoscope:", url_path="rural-doctor"),
            st.Page(lambda: render_minor_project_page("minor_aoi"), title="Industrial Defect AOI", icon=":material/search:", url_path="industrial-aoi"),
            st.Page(lambda: render_minor_project_page("minor_soil_rl"), title="Soil Moisture RL", icon=":material/eco:", url_path="soil-moisture-rl"),
        ],
    }
    pg = st.navigation(pages)
    pg.run()


if __name__ == "__main__":
    main()
