"""Dedicated scientific & interactive project pages."""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from components.arch_diagram import render_interactive_architecture
from data.portfolio_data import (
    FLAGSHIP_PROJECTS,
    MINOR_PROJECTS,
    MORPHOQNET_BENCHMARK,
    SOIL_RL_PER_CROP,
    SOIL_RL_PER_SCENARIO,
)
from data.project_architectures import PROJECT_ARCHITECTURES
from services.gemini_rag import ask_gemini_low_token

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
PLOTS_DIR = BASE_DIR / "assets" / "plots"


def _get_proj(proj_id: str) -> dict:
    for p in FLAGSHIP_PROJECTS:
        if p["id"] == proj_id:
            return p
    for m in MINOR_PROJECTS:
        if m["id"] == proj_id:
            return m
    raise KeyError(proj_id)


def _render_flagship_header(proj: dict) -> None:
    badges = proj.get("badges") or [{"text": proj["status_badge"], "color": proj["status_color"]}]
    badges_html = " &nbsp; ".join(
        f"<span class='badge badge-{b['color']}'>{b['text']}</span>" for b in badges
    )
    st.markdown(
        f"{badges_html} &nbsp; <span class='chip'>{proj['semester']}</span>",
        unsafe_allow_html=True,
    )
    st.title(proj["title"])
    st.caption(proj["subtitle"])

    m_cols = st.columns(len(proj["metrics"]))
    for col, m in zip(m_cols, proj["metrics"]):
        with col:
            st.markdown(
                f"<div class='metric-box'><div class='metric-val'>{m['value']}</div>"
                f"<div class='metric-lbl'>{m['label']}</div></div>",
                unsafe_allow_html=True,
            )
    st.write("")


def _render_scientific_overview(proj: dict, math_title: str, latex_eq: str, math_note: str) -> None:
    st.markdown("### Interactive System Architecture")
    arch = PROJECT_ARCHITECTURES[proj["id"]]
    render_interactive_architecture(arch["nodes"], arch["edges"], proj["id"])

    c1, c2 = st.columns([1.05, 1.25])
    with c1:
        st.markdown("### Problem & Rigor")
        st.markdown(f"<div class='bento-card'><h4>Problem Statement</h4><p>{proj['problem']}</p></div>", unsafe_allow_html=True)
        st.markdown(f"<div class='bento-card'><h4>Why It Stands Out</h4><p>{proj['why_it_stands_out']}</p></div>", unsafe_allow_html=True)
        chips = "".join(f"<span class='chip'>{t}</span>" for t in proj["tech"])
        st.markdown(f"<div class='chip-row'>{chips}</div>", unsafe_allow_html=True)

    with c2:
        st.markdown(f"### {math_title}")
        st.latex(latex_eq)
        st.caption(math_note)
        st.markdown("**Pipeline Stages**")
        for step in proj["architecture"]:
            st.markdown(f"- {step}")


def render_sem4_cnc_page() -> None:
    proj = _get_proj("sem4_cnc")
    _render_flagship_header(proj)
    _render_scientific_overview(
        proj,
        "Evidential Dempster-Shafer & Decision Policy",
        r"\begin{aligned} m_{12}(A) &= \frac{1}{1 - C} \sum_{B \cap D = A} m_1(B)\, m_2(D) \\ u &= \frac{K}{S_{\text{total}}} \end{aligned}",
        "Conflict-discounted belief combination across Audio, Vibration, and MTConnect encoders; epistemic uncertainty u and Open-Set OOD score u_m8 govern DIAGNOSE / REOBSERVE / ESCALATE.",
    )

    st.divider()
    st.markdown("### Recorded Empirical Benchmarks (`v5.0` Run-Level Test Split)")
    bench_path = DATA_DIR / "sem4" / "benchmark_results.csv"
    ablation_path = DATA_DIR / "sem4" / "ablation_study.csv"

    c1, c2 = st.columns([1.3, 1])
    with c1:
        if bench_path.exists():
            df_b = pd.read_csv(bench_path)
            df_b["Model"] = df_b["model_name"].str.replace(r"^Baseline: |^Model \d+: ", "", regex=True)
            fig = px.bar(
                df_b,
                x="Model",
                y=["test_accuracy", "test_macro_f1"],
                barmode="group",
                template="plotly_dark",
                height=360,
                title="Closed-Set & Open-Set Benchmark (Accuracy vs. Macro-F1)",
                labels={"value": "Score", "variable": "Metric"},
            )
            fig.update_layout(margin=dict(l=10, r=10, t=40, b=10), legend_title_text="")
            st.plotly_chart(fig, width="stretch")

    with c2:
        if ablation_path.exists():
            df_a = pd.read_csv(ablation_path)
            st.markdown("**Ablation Study (Quality Gate, Cross-Attention & Mixup)**")
            st.dataframe(
                df_a.style.format({"Accuracy": "{:.4f}", "Macro-F1": "{:.4f}", "ECE": "{:.4f}", "Brier": "{:.4f}"}),
                width="stretch",
                hide_index=True,
            )

    reports_path = DATA_DIR / "sem4" / "phase2_llm_reports.json"
    if reports_path.exists():
        st.markdown("### Recorded Phase 2 Shift-In-Charge Diagnostic Reports")
        reports = json.loads(reports_path.read_text(encoding="utf-8"))
        titles = [f"Scenario #{r['scenario']['id']}: {r['scenario']['title']} — [{r['payload']['decision']}]" for r in reports]
        sel = st.selectbox("Inspect Recorded Evaluation Scenario", range(len(titles)), format_func=lambda i: titles[i])
        chosen = reports[sel]
        col_p, col_r = st.columns([1, 1.3])
        with col_p:
            st.markdown("**Evidential Telemetry Payload**")
            st.json(chosen["payload"])
        with col_r:
            st.markdown("**Generated Shift-In-Charge Report**")
            st.markdown(chosen["llm_report"]["text"])

    with st.expander("View v5.0 Evaluation Plots (Stress Dropout, Calibration & Confusion Matrix)", expanded=False):
        p1, p2 = st.columns(2)
        if (PLOTS_DIR / "sem4_stress_dropout.png").exists():
            p1.image(str(PLOTS_DIR / "sem4_stress_dropout.png"), caption="Sensor Dropout & Noise Stress Test", width="stretch")
        if (PLOTS_DIR / "sem4_reliability.png").exists():
            p2.image(str(PLOTS_DIR / "sem4_reliability.png"), caption="Calibration & Reliability Diagram", width="stretch")
        p3, p4 = st.columns(2)
        if (PLOTS_DIR / "sem4_benchmark.png").exists():
            p3.image(str(PLOTS_DIR / "sem4_benchmark.png"), caption="Model 1-8 Comparison", width="stretch")
        if (PLOTS_DIR / "sem4_unified_cm.png").exists():
            p4.image(str(PLOTS_DIR / "sem4_unified_cm.png"), caption="Unified M7+M8 OOD Confusion Matrix", width="stretch")


@st.fragment
def _adaptive_learning_fragment() -> None:
    st.markdown("### Live Cognitive Model Explorer & Professor Chat")
    c_left, c_right = st.columns([1.15, 1])
    with c_left:
        st.markdown("**Interactive Ebbinghaus Retention Curve**")
        mastery = st.slider("Verified Concept Mastery (scales Stability S)", 0.20, 0.99, 0.78, 0.01)
        days_elapsed = st.slider("Days Since Last Review (t)", 0, 30, 6)
        stability = 4.0 + 26.0 * (mastery ** 1.5)
        t_vals = np.linspace(0, 30, 61)
        r_vals = np.exp(-t_vals / stability) * 100.0
        current_r = math.exp(-days_elapsed / stability) * 100.0

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=t_vals, y=r_vals, mode="lines", name="Retention %", line=dict(color="#38BDF8", width=3)))
        fig.add_hline(y=75, line_dash="dash", line_color="#FBBF24", annotation_text="75% Revision Trigger")
        fig.add_trace(go.Scatter(x=[days_elapsed], y=[current_r], mode="markers", name="Current", marker=dict(size=12, color="#34D399")))
        fig.update_layout(template="plotly_dark", height=290, xaxis_title="Days Elapsed (t)", yaxis_title="Retention (%)", margin=dict(l=10, r=10, t=20, b=10))
        st.plotly_chart(fig, width="stretch")
        status = "Due for Spaced Revision" if (current_r < 75 or days_elapsed > 14) else "Retention Healthy"
        st.write(f"**Estimated Retention:** `{current_r:.1f}%` — **{status}**")

    with c_right:
        st.markdown("**Professor Q&A**")
        topic = st.selectbox("Concept", ["Python Mutable Iteration", "Binary Search Complexity", "Bayesian Knowledge Tracing"])
        q = st.text_input("Ask a concept question", value="Why is mutating a list while iterating over it dangerous in Python?")
        if st.button("Ask Professor", width="stretch"):
            sys_p = (
                "You are a concise CS professor in Naveen's Adaptive Learning Platform. "
                "Explain in 3-4 sentences and end with 1 short verification question."
            )
            fb = (
                f"**{topic}**: Mutating a list during forward iteration shifts element indices, "
                "causing skipped items. Iterate over a slice copy (`items[:]`) or build a new list. "
                "*Quick check: What happens when two adjacent elements satisfy a removal condition?*"
            )
            res = ask_gemini_low_token(sys_p, f"Topic: {topic}\nQuestion: {q}", fb, max_tokens=220)
            st.markdown(res["text"])


def render_sem3_adaptive_page() -> None:
    proj = _get_proj("sem3_adaptive")
    _render_flagship_header(proj)
    _render_scientific_overview(
        proj,
        "Bayesian Knowledge Tracing & Ebbinghaus Retention",
        r"\begin{aligned} P(L_t \mid \text{obs}) &= \frac{P(\text{obs} \mid L_t)\,P(L_t)}{P(\text{obs})} \\ R(t) &= \exp\!\left(-\frac{t}{S(M)}\right) \end{aligned}",
        "Python enforces deterministic prerequisite gates, AST complexity checks, and confirmation barriers; the LLM only phrases explanations.",
    )
    st.divider()
    _adaptive_learning_fragment()


@st.fragment
def _genmlagent_fragment() -> None:
    st.markdown("### Live Dataset Fingerprinting & Multi-Agent Debate")
    choice = st.radio("Dataset Input", ["Sample: Iris", "Sample: Customer Churn (Toy)", "Upload CSV (<1 MB)"], horizontal=True)
    df = None
    if choice == "Sample: Iris":
        df = px.data.iris()
    elif choice == "Sample: Customer Churn (Toy)":
        df = pd.DataFrame({
            "tenure_months": [2, 24, 5, 48, 12, 36, 1, 60],
            "monthly_spend": [79.5, 45.0, 92.0, 39.5, 65.0, 52.0, 99.0, 41.0],
            "support_tickets": [4, 0, 5, 1, 2, 0, 6, 0],
            "contract": ["monthly", "annual", "monthly", "two_year", "monthly", "annual", "monthly", "two_year"],
            "churned": [1, 0, 1, 0, 0, 0, 1, 0],
        })
    else:
        up = st.file_uploader("Upload CSV", type=["csv"])
        if up is not None:
            df = pd.read_csv(up).head(500)

    if df is not None:
        st.dataframe(df.head(5), width="stretch")
        num_cols = df.select_dtypes(include="number").columns.tolist()
        cat_cols = df.select_dtypes(exclude="number").columns.tolist()
        miss_pct = float(df.isna().mean().mean() * 100)
        fp = f"Rows={len(df)}, Cols={len(df.columns)}, Numeric={num_cols}, Categorical={cat_cols}, MissingPct={miss_pct:.2f}%"
        st.code(f"Dataset Fingerprint: {fp}", language="text")

        if st.button("Run Multi-Agent Debate", width="stretch"):
            sys_p = (
                "You are GenMLAgent's Multi-Agent Debate & Meta-Learner. Given a dataset fingerprint, "
                "output a concise 2-agent debate (Cleaning Agent vs Feature Agent) and top 2 model recommendations."
            )
            fb = (
                f"**Multi-Agent Debate ({fp})**:\n"
                "- **Cleaning Agent**: Impute numeric medians, one-hot encode low-cardinality categoricals.\n"
                "- **Feature Agent**: Standardize skewed numeric columns and check target leakage.\n"
                "- **Meta-Learner Consensus**: `XGBoost` & `Random Forest` with Stratified 5-Fold CV."
            )
            res = ask_gemini_low_token(sys_p, f"Fingerprint: {fp}", fb, max_tokens=240)
            st.markdown(res["text"])


def render_sem2_genmlagent_page() -> None:
    proj = _get_proj("sem2_genmlagent")
    _render_flagship_header(proj)
    _render_scientific_overview(
        proj,
        "Meta-Learning Fingerprinting & Consensus Formulation",
        r"\pi^*(D) = \arg\max_{\pi \in \Pi} \; \mathbb{E}_{a \in \mathcal{A}}\!\left[ \text{Score}(a, \phi(D), \pi) \right]",
        "Dataset meta-features phi(D) guide model-family selection while a multi-agent debate consensus filters preprocessing transforms before execution.",
    )
    st.divider()
    _genmlagent_fragment()


def render_sem2_dl_brain_page() -> None:
    proj = _get_proj("sem2_dl_brain")
    _render_flagship_header(proj)
    _render_scientific_overview(
        proj,
        "Volumetric 3D Soft Dice Objective",
        r"\mathcal{L}_{\text{Dice}}(P, G) = 1 - \frac{2 \sum_{i=1}^{N} p_i g_i + \epsilon}{\sum_{i=1}^{N} p_i + \sum_{i=1}^{N} g_i + \epsilon} = 0.1078\text{ (Val)}",
        "3D patch-based training preserves inter-slice spatial continuity across tumor boundaries, achieving 0.1078 validation Dice Loss and 96.52% tumor classification accuracy.",
    )


def render_set_morphoqnet_page() -> None:
    proj = _get_proj("set_morphoqnet")
    _render_flagship_header(proj)
    _render_scientific_overview(
        proj,
        "Adaptive Quantum-Classical Gating & Gradient Bound",
        r"\begin{aligned} z &= g \odot z_{\text{classical}} + (1 - g) \odot z_{\text{quantum}} \\ \text{Var}\!\left[\partial \langle Z_i \rangle\right] &\ge \frac{c}{\text{poly}(N)} > 0 \end{aligned}",
        "Shallow circuit depth (L=3) with local Pauli-Z observables avoids barren plateaus while adaptive gating preserves classical residual flow on patient-disjoint BreaKHis 400x splits.",
    )

    st.divider()
    st.markdown("### 5-Seed Patient-Disjoint Benchmark (BreaKHis 400x)")
    df_m = pd.DataFrame(MORPHOQNET_BENCHMARK)
    c1, c2 = st.columns([1.3, 1])
    with c1:
        fig = px.bar(
            df_m,
            x="Architecture",
            y=["ROC_AUC", "Accuracy", "Macro_F1"],
            barmode="group",
            template="plotly_dark",
            height=360,
            labels={"value": "Score", "variable": "Metric"},
        )
        fig.update_layout(margin=dict(l=10, r=10, t=20, b=10), legend_title_text="")
        st.plotly_chart(fig, width="stretch")
    with c2:
        st.dataframe(df_m, width="stretch", hide_index=True)
        st.caption(
            "Paired hypothesis tests: MorphoQNet significantly outperforms MorphoCNN (+0.097 Macro-F1, p=0.043) "
            "and VGG16 (+0.091, p=0.047), while transparently reporting empirical parity with ConvNeXt-Tiny (p=0.529)."
        )


@st.fragment
def _rural_doctor_fragment() -> None:
    st.markdown("### Live Primary-Care Symptom Triage")
    st.warning("Educational portfolio demonstration only — not a substitute for licensed medical care.")
    symptoms = st.text_area(
        "Enter patient presentation",
        value="3-day high fever, body ache, mild dehydration, rural clinic with basic blood test availability.",
        height=90,
    )
    if st.button("Analyze Symptoms", width="stretch"):
        sys_p = (
            "You are a rural primary-care triage assistant. Provide 4 concise bullet points: "
            "1) Red-flag check, 2) Possible causes to screen, 3) Safe supportive care, "
            "4) District hospital referral triggers. End with a brief medical disclaimer."
        )
        fb = (
            "- **Red-Flag Check**: Screen for altered sensorium, persistent vomiting, dyspnea, or hypotension.\n"
            "- **Screening**: Consider viral fever, dengue, malaria, or typhoid via CBC/rapid antigen tests.\n"
            "- **Supportive Care**: Oral rehydration (ORS) and temperature monitoring.\n"
            "- **Referral**: Escalate immediately if red flags appear or fever persists >72 hours.\n"
            "*Disclaimer: Educational demo only; confirm with a qualified physician.*"
        )
        res = ask_gemini_low_token(sys_p, f"Patient presentation: {symptoms}", fb, max_tokens=240)
        st.markdown(res["text"])


def render_minor_project_page(proj_id: str) -> None:
    proj = _get_proj(proj_id)
    st.markdown(f"<span class='badge badge-cyan'>{proj['tagline']}</span>", unsafe_allow_html=True)
    st.title(proj["title"])
    st.write(proj["description"])

    if proj.get("metrics"):
        m_cols = st.columns(len(proj["metrics"]))
        for col, m in zip(m_cols, proj["metrics"]):
            with col:
                st.markdown(
                    f"<div class='metric-box'><div class='metric-val'>{m['value']}</div>"
                    f"<div class='metric-lbl'>{m['label']}</div></div>",
                    unsafe_allow_html=True,
                )

    st.write("")
    chips = "".join(f"<span class='chip'>{t}</span>" for t in proj["tech"])
    st.markdown(f"<div class='chip-row'>{chips}</div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("### Interactive System Architecture")
    arch = PROJECT_ARCHITECTURES[proj_id]
    render_interactive_architecture(arch["nodes"], arch["edges"], proj_id)

    if proj_id == "minor_soil_rl":
        st.divider()
        st.markdown("### 500-Episode DQN Evaluation (`irrigation_dqn_v2.pt`)")
        c1, c2 = st.columns(2)
        with c1:
            df_crop = pd.DataFrame(SOIL_RL_PER_CROP)
            fig_c = px.bar(
                df_crop, x="Crop", y="Avg_Return", color="Survival_Rate",
                template="plotly_dark", height=320, title="Average Return & Survival (%) by Crop",
                labels={"Avg_Return": "Avg Return", "Survival_Rate": "Survival %"},
            )
            fig_c.update_layout(margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_c, width="stretch")
        with c2:
            df_sc = pd.DataFrame(SOIL_RL_PER_SCENARIO)
            fig_s = px.bar(
                df_sc, x="Scenario", y="Avg_Return", color="Survival_Rate",
                template="plotly_dark", height=320, title="Average Return & Survival (%) by Weather",
                labels={"Avg_Return": "Avg Return", "Survival_Rate": "Survival %"},
            )
            fig_s.update_layout(margin=dict(l=10, r=10, t=40, b=10))
            st.plotly_chart(fig_s, width="stretch")

    if proj_id == "minor_rural_doc":
        st.divider()
        _rural_doctor_fragment()
