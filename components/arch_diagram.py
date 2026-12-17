"""Collision-free interactive animated SVG architecture diagram component."""

from __future__ import annotations

import html
import json
from typing import Any

import streamlit as st

NODE_W = 192
NODE_H = 78
GAP_X = 58
GAP_Y = 50
PAD_X = 26
PAD_Y = 26

COLOR_MAP = {
    "cyan": ("#06B6D4", "rgba(6, 182, 212, 0.14)"),
    "violet": ("#8B5CF6", "rgba(139, 92, 246, 0.15)"),
    "emerald": ("#10B981", "rgba(16, 185, 129, 0.14)"),
    "amber": ("#F59E0B", "rgba(245, 158, 11, 0.14)"),
    "coral": ("#F43F5E", "rgba(244, 63, 94, 0.14)"),
}


def node_rect(col: int, row: int) -> tuple[int, int, int, int]:
    x = PAD_X + col * (NODE_W + GAP_X)
    y = PAD_Y + row * (NODE_H + GAP_Y)
    return x, y, NODE_W, NODE_H


def compute_edge_path(src: dict, dst: dict) -> str:
    """Compute collision-free SVG path between two grid-aligned nodes."""
    c1, r1 = src["col"], src["row"]
    c2, r2 = dst["col"], dst["row"]
    x1, y1, w1, h1 = node_rect(c1, r1)
    x2, y2, w2, h2 = node_rect(c2, r2)

    if r1 == r2 and c2 == c1 + 1:
        return f"M {x1 + w1} {y1 + h1 // 2} L {x2 - 4} {y2 + h2 // 2}"

    if c1 == c2 and r2 == r1 + 1:
        return f"M {x1 + w1 // 2} {y1 + h1} L {x2 + w2 // 2} {y2 - 4}"

    if c2 == c1 + 1:
        sx, sy = x1 + w1, y1 + h1 // 2
        ex, ey = x2 - 4, y2 + h2 // 2
        mx = (sx + ex) // 2
        return f"M {sx} {sy} C {mx} {sy}, {mx} {ey}, {ex} {ey}"

    # Skip-column or feedback edge: route cleanly through horizontal gutter above/below
    gutter_y = min(y1, y2) - 22 if r1 == 0 and r2 == 0 else max(y1 + h1, y2 + h2) + 22
    sx, sy = x1 + w1 // 2, (y1 if gutter_y < y1 else y1 + h1)
    ex, ey = x2 + w2 // 2, (y2 - 4 if gutter_y < y2 else y2 + h2 + 4)
    return f"M {sx} {sy} L {sx} {gutter_y} L {ex} {gutter_y} L {ex} {ey}"


def render_interactive_architecture(
    nodes: list[dict[str, Any]],
    edges: list[tuple[str, str]],
    diagram_id: str,
) -> None:
    """Render an animated SVG workflow with click-to-inspect scientific drawer."""
    max_col = max(n["col"] for n in nodes)
    max_row = max(n["row"] for n in nodes)
    svg_w = PAD_X * 2 + (max_col + 1) * NODE_W + max_col * GAP_X
    svg_h = PAD_Y * 2 + (max_row + 1) * NODE_H + max_row * GAP_Y + 18

    node_by_id = {n["id"]: n for n in nodes}

    edge_svgs = []
    for src_id, dst_id in edges:
        src = node_by_id[src_id]
        dst = node_by_id[dst_id]
        d = compute_edge_path(src, dst)
        stroke, _ = COLOR_MAP.get(src.get("color", "cyan"), COLOR_MAP["cyan"])
        edge_svgs.append(
            f'<path class="flow-edge" d="{d}" stroke="{stroke}" stroke-opacity="0.72" '
            f'stroke-width="2.2" fill="none" marker-end="url(#arrow-{diagram_id})" />'
        )

    node_svgs = []
    for idx, n in enumerate(nodes):
        x, y, w, h = node_rect(n["col"], n["row"])
        stroke, fill = COLOR_MAP.get(n.get("color", "cyan"), COLOR_MAP["cyan"])
        title = html.escape(n["label"])
        sub = html.escape(n["sub"])
        active_cls = "active-node" if idx == 0 else ""
        node_svgs.append(
            f"""
            <g class="arch-node {active_cls}" data-id="{html.escape(n['id'])}"
               onclick="selectNode('{html.escape(n['id'])}')">
                <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"
                      fill="{fill}" stroke="{stroke}" stroke-width="1.8" />
                <text x="{x + w // 2}" y="{y + 33}" class="n-title">{title}</text>
                <text x="{x + w // 2}" y="{y + 53}" class="n-sub">{sub}</text>
            </g>
            """
        )

    payload_json = json.dumps(node_by_id)
    first_id = nodes[0]["id"]
    rendered_svg_h = int(svg_h * (960.0 / max(svg_w, 1)))
    total_height = max(430, rendered_svg_h + 205)

    html_doc = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8" />
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@600;700&display=swap');
        * {{ box-sizing: border-box; }}
        body {{
            margin: 0;
            padding: 0;
            overflow: hidden;
            background: transparent;
            color: #F4F4F5;
            font-family: 'Inter', sans-serif;
        }}
        .wrap {{
            background: rgba(15, 18, 28, 0.88);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 16px;
            padding: 14px 16px;
        }}
        .hint {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 11px;
            color: #94A3B8;
            margin-bottom: 8px;
            display: flex;
            justify-content: space-between;
        }}
        svg {{
            width: 100%;
            height: auto;
            display: block;
            border-radius: 10px;
            background: rgba(9, 9, 14, 0.7);
        }}
        .n-title {{
            font-family: 'Space Grotesk', sans-serif;
            font-size: 12.5px;
            font-weight: 700;
            fill: #F8FAFC;
            text-anchor: middle;
            pointer-events: none;
        }}
        .n-sub {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 10px;
            fill: #CBD5E1;
            text-anchor: middle;
            pointer-events: none;
        }}
        .arch-node {{
            cursor: pointer;
            transition: filter 0.22s ease, transform 0.22s ease;
        }}
        .arch-node:hover {{
            filter: brightness(1.22) drop-shadow(0 0 8px rgba(56, 189, 248, 0.45));
        }}
        .active-node rect {{
            stroke-width: 3px;
            filter: drop-shadow(0 0 10px rgba(56, 189, 248, 0.55));
        }}
        .flow-edge {{
            stroke-dasharray: 7 5;
            animation: flowDash 18s linear infinite;
        }}
        @keyframes flowDash {{
            to {{ stroke-dashoffset: -600; }}
        }}
        .inspector {{
            margin-top: 12px;
            background: rgba(24, 28, 42, 0.92);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-radius: 12px;
            padding: 12px 15px;
        }}
        .insp-head {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 6px;
        }}
        .insp-title {{
            font-family: 'Space Grotesk', sans-serif;
            font-size: 15px;
            font-weight: 700;
            color: #38BDF8;
        }}
        .insp-badge {{
            font-family: 'JetBrains Mono', monospace;
            font-size: 11px;
            padding: 2px 8px;
            border-radius: 999px;
            background: rgba(56, 189, 248, 0.14);
            color: #7DD3FC;
            border: 1px solid rgba(56, 189, 248, 0.35);
        }}
        .insp-body {{
            font-size: 13px;
            color: #E2E8F0;
            line-height: 1.5;
        }}
        .insp-meta {{
            margin-top: 6px;
            font-family: 'JetBrains Mono', monospace;
            font-size: 11.5px;
            color: #94A3B8;
        }}
        @media (prefers-reduced-motion: reduce) {{
            .flow-edge {{ animation: none !important; }}
            .arch-node {{ transition: none !important; }}
        }}
    </style>
    </head>
    <body>
    <div class="wrap">
        <div class="hint">
            <span>INTERACTIVE ARCHITECTURE WORKFLOW</span>
            <span>Click any node to inspect inputs, math &amp; role</span>
        </div>
        <svg viewBox="0 0 {svg_w} {svg_h}" xmlns="http://www.w3.org/2000/svg">
            <defs>
                <marker id="arrow-{diagram_id}" viewBox="0 0 10 10" refX="8" refY="5"
                        markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8" />
                </marker>
            </defs>
            {''.join(edge_svgs)}
            {''.join(node_svgs)}
        </svg>
        <div class="inspector" id="insp">
            <div class="insp-head">
                <span class="insp-title" id="insp-title"></span>
                <span class="insp-badge" id="insp-sub"></span>
            </div>
            <div class="insp-body" id="insp-detail"></div>
            <div class="insp-meta" id="insp-io"></div>
        </div>
    </div>
    <script>
        const NODES = {payload_json};
        function selectNode(id) {{
            const n = NODES[id];
            if (!n) return;
            document.querySelectorAll('.arch-node').forEach(el => {{
                el.classList.toggle('active-node', el.dataset.id === id);
            }});
            document.getElementById('insp-title').textContent = n.label;
            document.getElementById('insp-sub').textContent = n.sub;
            document.getElementById('insp-detail').textContent = n.detail;
            document.getElementById('insp-io').textContent = 'I/O: ' + n.io;
        }}
        selectNode("{first_id}");
    </script>
    </body>
    </html>
    """
    st.iframe(html_doc, width="stretch", height=total_height)
