"""Modern editorial design system: Space Grotesk, JetBrains Mono, animated mesh & Bento cards."""

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500;700&family=Space+Grotesk:wght@500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

h1, h2, h3, h4, .hero-title {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.02em;
}

code, pre, .mono-text, .chip, .hero-kicker {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Animated Gradient Mesh Canvas */
.stApp {
    background:
        radial-gradient(at 88% 12%, rgba(6, 182, 212, 0.16) 0px, transparent 48%),
        radial-gradient(at 12% 85%, rgba(139, 92, 246, 0.16) 0px, transparent 48%),
        radial-gradient(at 52% 45%, rgba(16, 185, 129, 0.08) 0px, transparent 52%),
        #09090B !important;
    background-size: 180% 180%;
    animation: meshShift 16s ease infinite;
}

@keyframes meshShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pageEnter {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes pulseDot {
    0%, 100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.65); }
    50% { box-shadow: 0 0 0 7px rgba(16, 185, 129, 0); }
}

[data-testid="stMainBlockContainer"], .block-container {
    width: 100% !important;
    max-width: 1220px !important;
    padding-top: 3.8rem !important;
    padding-bottom: 4.5rem !important;
}

[data-testid="stMainBlockContainer"] > div {
    animation: pageEnter 0.42s cubic-bezier(0.22, 1, 0.36, 1) both;
}

/* Subtle sidebar navigation transition */
[data-testid="stSidebarNav"] a {
    transition: background-color 0.2s ease, transform 0.2s ease !important;
    border-radius: 10px !important;
}
[data-testid="stSidebarNav"] a:hover {
    transform: translateX(4px);
}

/* Ensure interactive architecture iframes span full container width without scrollbars */
iframe {
    width: 100% !important;
}
iframe[height="2"] {
    position: fixed !important;
    bottom: 0 !important;
    right: 0 !important;
    width: 2px !important;
    height: 2px !important;
    opacity: 0 !important;
    pointer-events: none !important;
}

.icon-inline {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    vertical-align: middle;
}

/* Hero Bento Card */
.hero-card {
    background: linear-gradient(135deg, rgba(18, 18, 25, 0.88) 0%, rgba(12, 16, 28, 0.94) 100%);
    border: 1px solid rgba(56, 189, 248, 0.28);
    border-radius: 18px;
    padding: 1.75rem 2rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 12px 36px rgba(0, 0, 0, 0.42);
    animation: fadeUp 0.5s ease-out both;
}

.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.76rem;
    color: #34D399;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.3);
    padding: 0.24rem 0.7rem;
    border-radius: 999px;
    margin-bottom: 0.6rem;
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #10B981;
    animation: pulseDot 2s infinite;
}

.hero-title {
    font-size: 2.45rem;
    font-weight: 700;
    background: linear-gradient(90deg, #F8FAFC 0%, #38BDF8 55%, #C084FC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.12;
    margin: 0 0 0.45rem 0;
}

.hero-sub {
    font-size: 1rem;
    color: #CBD5E1;
    line-height: 1.58;
    margin: 0;
}

/* Bento Glass Cards */
.bento-card {
    background: rgba(18, 18, 25, 0.74);
    border: 1px solid rgba(255, 255, 255, 0.09);
    backdrop-filter: blur(12px);
    border-radius: 16px;
    padding: 1.45rem 1.6rem;
    margin-bottom: 1.25rem;
    transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.28s ease, box-shadow 0.28s ease;
    animation: fadeUp 0.55s ease-out both;
}

.bento-card:hover {
    transform: translateY(-4px);
    border-color: rgba(56, 189, 248, 0.45);
    box-shadow: 0 12px 28px -8px rgba(56, 189, 248, 0.22);
}

.bento-card h4 {
    margin: 0 0 0.4rem 0;
    color: #F8FAFC;
    font-size: 1.06rem;
    font-weight: 600;
}

.bento-card p {
    color: #CBD5E1;
    font-size: 0.9rem;
    line-height: 1.52;
    margin: 0 0 0.65rem 0;
}

/* Status Badges */
.badge {
    display: inline-block;
    white-space: nowrap;
    padding: 0.24rem 0.7rem;
    border-radius: 999px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    margin-bottom: 0.35rem;
}
.badge-amber { background: rgba(245, 158, 11, 0.16); color: #FBBF24; border: 1px solid rgba(245, 158, 11, 0.38); }
.badge-purple { background: rgba(168, 85, 247, 0.18); color: #C084FC; border: 1px solid rgba(168, 85, 247, 0.4); }
.badge-cyan { background: rgba(6, 182, 212, 0.16); color: #22D3EE; border: 1px solid rgba(6, 182, 212, 0.38); }
.badge-emerald { background: rgba(16, 185, 129, 0.16); color: #34D399; border: 1px solid rgba(16, 185, 129, 0.38); }
.badge-coral { background: rgba(244, 63, 94, 0.16); color: #FB7185; border: 1px solid rgba(244, 63, 94, 0.38); }

/* Tech Chips */
.chip-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
    margin-top: 0.4rem;
}
.chip {
    background: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(148, 163, 184, 0.24);
    color: #E2E8F0;
    padding: 0.22rem 0.58rem;
    border-radius: 6px;
    font-size: 0.74rem;
    white-space: nowrap;
}

.katex-display {
    overflow-x: auto;
    overflow-y: hidden;
    max-width: 100%;
    font-size: 0.92em;
    padding: 0.25rem 0;
}

/* KPI Metric Boxes */
.metric-box {
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(139, 92, 246, 0.26);
    border-radius: 12px;
    padding: 0.85rem 0.75rem;
    min-height: 92px;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    transition: border-color 0.25s ease, transform 0.25s ease;
    animation: fadeUp 0.6s ease-out both;
}
.metric-box:hover {
    transform: translateY(-2px);
    border-color: rgba(56, 189, 248, 0.5);
}
.metric-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.05rem;
    font-weight: 700;
    color: #38BDF8;
    line-height: 1.25;
    word-break: keep-all;
}
.metric-lbl {
    font-size: 0.74rem;
    color: #94A3B8;
    margin-top: 0.15rem;
}

@media (prefers-reduced-motion: reduce) {
    .stApp, .hero-card, .bento-card, .metric-box, .status-dot,
    [data-testid="stMainBlockContainer"] > div,
    [data-testid="stSidebarNav"] a {
        animation: none !important;
        transition: none !important;
    }
}
</style>
"""
