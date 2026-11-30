import html
import os
import pathlib
import re
import subprocess
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape as xml_escape
from PIL import Image, ImageDraw, ImageFont

EDGE_PATHS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

CANVAS_W = 1650
CANVAS_H = 930

# Single Source of Truth for .drawio, .svg, and .png (Edge headless or Pillow fallback)
FIGURE1_SPEC = {
    "title": "OurRide Research Methodology Workflow: From Context Scoping to Empirical Evaluation",
    "subtitle": "A Design-Led, Requirements-Driven Approach Addressing Local Errand Mobility and UN Sustainable Development Goals",
    "feedback_label": "Empirical qualitative feedback informing iterative mechanism refinement",
    "phases": [
        {
            "id": "p1",
            "title": "Phase 1: Context Scoping",
            "x": 30,
            "w": 290,
            "fill": "#EFF6FF",
            "stroke": "#93C5FD",
            "header_fill": "#2563EB",
            "badge_fill": "#DBEAFE",
            "badge_text": "#1E40AF",
            "card_stroke": "#DBEAFE",
            "cards": [
                {
                    "title": "1.1 Community Mobility Needs",
                    "h": 205,
                    "lines": [
                        ("• Youth & student demographic", True, None),
                        ("  Targeting urban youth communities", False, None),
                        ("  in dense Dhaka suburban hubs", False, None),
                        ("• Public transit fragmentation", True, None),
                        ("  High expense of formal ride-hailing;", False, None),
                        ("  rickshaw unpredictability & delays", False, None),
                        ("• Literature anchor: [1], [2]", True, None),
                    ],
                },
                {
                    "title": "1.2 Errand-Running Mobility",
                    "h": 220,
                    "lines": [
                        ("• The Short-Hop Transit Trap", True, None),
                        ("  Cumulative cost burden of repeated", False, None),
                        ("  rickshaw hailing for errands (P2)", False, None),
                        ("• Failure of Corporate E-Scooters", True, None),
                        ("  Dockless e-scooters (SKOOT) failed:", False, None),
                        ("  fragile build, main road bans,", False, None),
                        ("  and surge pricing (2-4 BDT/min)", False, None),
                        ("• Empirical grounding: P2 findings", True, None),
                    ],
                },
                {
                    "title": "1.3 Idle-Capacity Opportunity",
                    "h": 215,
                    "lines": [
                        ("• Asset Underutilization", True, None),
                        ("  Privately owned two-wheelers sit", False, None),
                        ("  idle 4-6 hours daily during study/work", False, None),
                        ("• Sharing Economy Framing [3]", True, None),
                        ("  Unlocking physical idle capacity as", False, None),
                        ("  shared community resources", False, None),
                        ("• Sustainable HCI & SDGs [4]", True, None),
                        ("  Work (8.3), Transit (11.2), Use (12.2)", False, None),
                    ],
                },
            ],
        },
        {
            "id": "p2",
            "title": "Phase 2: Requirements Spec",
            "x": 350,
            "w": 295,
            "fill": "#EEF2FF",
            "stroke": "#A5B4FC",
            "header_fill": "#4F46E5",
            "badge_fill": "#E0E7FF",
            "badge_text": "#3730A3",
            "card_stroke": "#E0E7FF",
            "cards": [
                {
                    "title": "2.1 Engineering Framework",
                    "h": 205,
                    "lines": [
                        ("• IEEE Std 830 Specification", True, None),
                        ("  Systematic software requirements", False, None),
                        ("  specification for multi-actor platform", False, None),
                        ("• Tri-Party Marketplace", True, None),
                        ("  Formal requirements covering Owners,", False, None),
                        ("  Hourly Renters, and Hop Passengers", False, None),
                        ("• Methodological anchor: [5]", True, None),
                    ],
                },
                {
                    "title": "2.2 Stakeholder Requirements",
                    "h": 220,
                    "lines": [
                        ("• Owner P1: Asset Security", True, None),
                        ("  Theft/insurance worry, deposit, license, GPS", False, None),
                        ("• Owner P4: Governance & Supply", True, None),
                        ("  Regulatory checklist, accountability, peak overlap", False, None),
                        ("• Renter (P2) & Passenger (P3)", True, None),
                        ("  Affordable errands (P2); trusted peers (P3)", False, None),
                    ],
                },
                {
                    "title": "2.3 Tension Identification",
                    "h": 215,
                    "lines": [
                        ("• Asset Protection vs Surveillance", True, None),
                        ("  Owners demand tracking; renters fear", False, None),
                        ("  invasive off-trip location tracking", False, None),
                        ("• Trip Chaining Heterogeneity", True, None),
                        ('  P2 embraces passenger rides ("great deal");', False, None),
                        ('  P3 strictly refuses ("safety first")', False, None),
                        ("• Design Resolution: Elective Rides", True, None),
                        ("  Trip chaining must be strictly elective", False, None),
                    ],
                },
            ],
        },
        {
            "id": "p3",
            "title": "Phase 3: Sustainability Mechanisms",
            "x": 675,
            "w": 315,
            "fill": "#ECFDF5",
            "stroke": "#6EE7B7",
            "header_fill": "#059669",
            "badge_fill": "#D1FAE5",
            "badge_text": "#065F46",
            "card_stroke": "#D1FAE5",
            "cards": [
                {
                    "title": "M1: Idle-Window Listing",
                    "h": 145,
                    "lines": [
                        ("• Weekly recurring availability schedules", False, None),
                        ("• Synchronized to study/work hours [3]", False, None),
                        ("• Multiplies utility per vehicle (SDG 12.2)", False, None),
                        ("Outcome: Reduces community vehicle demand", True, "#047857"),
                    ],
                },
                {
                    "title": "M2: Transparent Pricing",
                    "h": 145,
                    "lines": [
                        ("• Base hourly rental rate + wear-and-tear fee", False, None),
                        ("• Makes vehicle depreciation explicit [6]", False, None),
                        ("• Commission-free peer financial returns", False, None),
                        ("Outcome: Fair peer earnings (SDG 8.3)", True, "#047857"),
                    ],
                },
                {
                    "title": "M3: Elective Trip Chaining",
                    "h": 150,
                    "lines": [
                        ("• Renters accept/counter passenger hops [7]", False, None),
                        ("• Subsidizes rental expense for errand-runners", False, None),
                        ("• Strictly elective to respect risk tolerances", False, None),
                        ("Outcome: Higher occupancy & income (SDG 8, 11)", True, "#047857"),
                    ],
                },
                {
                    "title": "M4: Session-Scoped GPS & Geofencing",
                    "h": 194,
                    "highlight": True,
                    "badge_fill": "#10B981",
                    "badge_text": "#FFFFFF",
                    "card_stroke": "#10B981",
                    "lines": [
                        ("• Active GPS strictly during rental session", True, "#065F46"),
                        ("• Supabase Realtime WebSocket broadcast", False, None),
                        ("• 10 km geofence boundary & audio breach alarm", False, None),
                        ("• ZERO pre-trip or post-trip surveillance", True, "#065F46"),
                        ("• Mandatory pre/post photo-video baseline", False, None),
                        ("Outcome: Asset security + privacy (SDG 10, 11)", True, "#047857"),
                    ],
                },
            ],
        },
        {
            "id": "p4",
            "title": "Phase 4: Prototype Iterations",
            "x": 1020,
            "w": 280,
            "fill": "#FFFBEB",
            "stroke": "#FDE68A",
            "header_fill": "#D97706",
            "badge_fill": "#FEF3C7",
            "badge_text": "#92400E",
            "card_stroke": "#FEF3C7",
            "cards": [
                {
                    "title": "4.1 Research through Design",
                    "h": 195,
                    "lines": [
                        ("• Full-Stack PWA Architecture", True, None),
                        ("  React 18 frontend + FastAPI backend", False, None),
                        ("  + SQLite / Supabase database", False, None),
                        ("• Realtime WebSocket Layer", True, None),
                        ("  Supabase Realtime for live tracking", False, None),
                        ("  and booking event synchronization", False, None),
                    ],
                },
                {
                    "title": "4.2 Prototype Screens (Fig. 2)",
                    "h": 235,
                    "lines": [
                        ("• (a) Owner Dashboard", True, None),
                        ("  Schedules, listings, booking approvals", False, None),
                        ("• (b) Renter Dashboard", True, None),
                        ("  Vehicle search, hourly booking, errands", False, None),
                        ("• (c) Passenger Confirmed Ride", True, None),
                        ("  Negotiated fare & verified peer identity", False, None),
                        ("• (d) Booking-Scoped Chat", True, None),
                        ("  Credential privacy warning banner", False, None),
                        ("• (e) Realtime Tracker Map", True, None),
                        ("  Leaflet radius map & geofence alert", False, None),
                    ],
                },
                {
                    "title": "4.3 Security Implementation",
                    "h": 214,
                    "lines": [
                        ("• Driver License Verification", True, None),
                        ("  Mandatory legal vetting before rental", False, None),
                        ("• Pre/Post Condition Media", True, None),
                        ("  Eliminates disputes over damage", False, None),
                        ("• Web Audio API Alarm", True, None),
                        ("  Immediate audible notification upon", False, None),
                        ("  geofence perimeter breach", False, None),
                    ],
                },
            ],
        },
        {
            "id": "p5",
            "title": "Phase 5: Empirical Evaluation",
            "x": 1330,
            "w": 290,
            "fill": "#FAF5FF",
            "stroke": "#DDD6FE",
            "header_fill": "#7C3AED",
            "badge_fill": "#EDE9FE",
            "badge_text": "#5B21B6",
            "card_stroke": "#EDE9FE",
            "cards": [
                {
                    "title": "5.1 Qualitative Study",
                    "h": 195,
                    "lines": [
                        ("• Formative Interviews (P1-P4)", True, None),
                        ("  In-depth contextual inquiries with", False, None),
                        ("  owners, renters, and passengers", False, None),
                        ("• Thematic Analysis", True, None),
                        ("  Empirical stakeholder tension", False, None),
                        ("  and behavioral validation", False, None),
                    ],
                },
                {
                    "title": "5.2 Empirical Findings",
                    "h": 235,
                    "lines": [
                        ("• P1 (Owner):", True, None),
                        ("  Theft/insurance worry; GPS, license & deposit", False, None),
                        ("• P4 (Owner):", True, None),
                        ('  "Regulatory kechal"; accountability; peak overlap', False, None),
                        ("• P2 (Renter):", True, None),
                        ('  Rickshaw fatigue; SKOOT failure; "great deal"', False, None),
                        ("• P3 (Passenger):", True, None),
                        ('  Rejects reckless riders; "safety first"', False, None),
                    ],
                },
                {
                    "title": "5.3 Tri-Pillar Impact [8]",
                    "h": 214,
                    "lines": [
                        ("• Economic Pillar (SDG 8.3)", True, None),
                        ("  Commission-free peer earnings", False, None),
                        ("• Social Pillar (SDG 10.2, 11.2)", True, None),
                        ("  Affordable youth community transit", False, None),
                        ("• Environmental Pillar (SDG 12.2)", True, None),
                        ("  Vehicle utility maximization without", False, None),
                        ("  additional fleet manufacturing", False, None),
                    ],
                },
            ],
        },
    ],
}


def _format_drawio_card_html(card, default_badge_text):
    title_html = f'<b style="color:#0F172A;font-size:11px;">{html.escape(card["title"], quote=True)}</b>'
    line_parts = [title_html]
    for text, is_bold, color_override in card["lines"]:
        escaped = html.escape(text, quote=True)
        color = color_override or ("#1E293B" if is_bold else "#475569")
        if is_bold:
            line_parts.append(f'<b style="color:{color};font-size:10px;">{escaped}</b>')
        else:
            line_parts.append(f'<span style="color:{color};font-size:10px;">{escaped}</span>')
    return "<br>".join(line_parts)


def build_drawio_xml(spec):
    """Generates standard uncompressed draw.io XML file directly from FIGURE1_SPEC."""
    mxfile = ET.Element(
        "mxfile",
        {
            "host": "app.diagrams.net",
            "modified": "2026-11-30T10:50:00.000Z",
            "agent": "OurRide-SingleSource-Generator/2.0",
            "version": "21.6.8",
            "type": "device",
        },
    )
    diagram = ET.SubElement(
        mxfile,
        "diagram",
        {
            "id": "ourride_workflow",
            "name": "OurRide Methodology Workflow",
        },
    )
    model = ET.SubElement(
        diagram,
        "mxGraphModel",
        {
            "dx": "1422",
            "dy": "794",
            "grid": "1",
            "gridSize": "10",
            "guides": "1",
            "tooltips": "1",
            "connect": "1",
            "arrows": "1",
            "fold": "1",
            "page": "1",
            "pageScale": "1",
            "pageWidth": str(CANVAS_W),
            "pageHeight": str(CANVAS_H),
            "math": "0",
            "shadow": "0",
        },
    )
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

    # Title Banner
    title_html = (
        f'<b style="font-size:18px;">{html.escape(spec["title"], quote=True)}</b><br>'
        f'<span style="font-size:12px;color:#475569;">{html.escape(spec["subtitle"], quote=True)}</span>'
    )
    title_cell = ET.SubElement(
        root,
        "mxCell",
        {
            "id": "title",
            "value": title_html,
            "style": "rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#CBD5E1;fontFamily=Segoe UI;align=center;",
            "vertex": "1",
            "parent": "1",
        },
    )
    ET.SubElement(
        title_cell,
        "mxGeometry",
        {"x": "30", "y": "20", "width": "1590", "height": "58", "as": "geometry"},
    )

    phases = spec["phases"]
    for p in phases:
        container = ET.SubElement(
            root,
            "mxCell",
            {
                "id": p["id"],
                "value": "",
                "style": f"rounded=1;whiteSpace=wrap;html=1;fillColor={p['fill']};strokeColor={p['stroke']};strokeWidth=1.5;verticalAlign=top;arcSize=4;",
                "vertex": "1",
                "parent": "1",
            },
        )
        ET.SubElement(
            container,
            "mxGeometry",
            {"x": str(p["x"]), "y": "95", "width": str(p["w"]), "height": "735", "as": "geometry"},
        )

        header = ET.SubElement(
            root,
            "mxCell",
            {
                "id": f"{p['id']}_hdr",
                "value": f'<b style="font-size:13px;color:#FFFFFF;">{html.escape(p["title"], quote=True)}</b>',
                "style": f"rounded=1;whiteSpace=wrap;html=1;fillColor={p['header_fill']};strokeColor=none;align=center;arcSize=10;",
                "vertex": "1",
                "parent": "1",
            },
        )
        ET.SubElement(
            header,
            "mxGeometry",
            {"x": str(p["x"] + 10), "y": "105", "width": str(p["w"] - 20), "height": "38", "as": "geometry"},
        )

        curr_y = 153
        for idx, card in enumerate(p["cards"]):
            stroke_color = card.get("card_stroke", p["card_stroke"])
            stroke_w = "1.8" if card.get("highlight") else "1"
            item_cell = ET.SubElement(
                root,
                "mxCell",
                {
                    "id": f"{p['id']}_it{idx}",
                    "value": _format_drawio_card_html(card, p["badge_text"]),
                    "style": (
                        f"rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor={stroke_color};"
                        f"strokeWidth={stroke_w};align=left;verticalAlign=top;spacingTop=8;spacingLeft=8;spacingRight=8;arcSize=6;"
                    ),
                    "vertex": "1",
                    "parent": "1",
                },
            )
            ET.SubElement(
                item_cell,
                "mxGeometry",
                {
                    "x": str(p["x"] + 10),
                    "y": str(curr_y),
                    "width": str(p["w"] - 20),
                    "height": str(card["h"]),
                    "as": "geometry",
                },
            )
            curr_y += card["h"] + 10

    # Connecting arrows between phases
    for idx in range(len(phases) - 1):
        left_p = phases[idx]
        right_p = phases[idx + 1]
        x1 = left_p["x"] + left_p["w"]
        x2 = right_p["x"]
        edge = ET.SubElement(
            root,
            "mxCell",
            {
                "id": f"arrow_{idx}",
                "value": "",
                "style": "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#2563EB;strokeWidth=2.5;endArrow=block;endFill=1;",
                "edge": "1",
                "parent": "1",
            },
        )
        geo = ET.SubElement(edge, "mxGeometry", {"relative": "1", "as": "geometry"})
        ET.SubElement(geo, "mxPoint", {"x": str(x1), "y": "462", "as": "sourcePoint"})
        ET.SubElement(geo, "mxPoint", {"x": str(x2), "y": "462", "as": "targetPoint"})

    # Bottom Feedback Loop
    p3 = phases[2]
    p5 = phases[4]
    src_x = p5["x"] + p5["w"] // 2
    dst_x = p3["x"] + p3["w"] // 2
    feedback = ET.SubElement(
        root,
        "mxCell",
        {
            "id": "feedback_loop",
            "value": f'<b style="font-size:10px;color:#4338CA;">{html.escape(spec["feedback_label"], quote=True)}</b>',
            "style": "edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#4F46E5;strokeWidth=1.8;dashed=1;endArrow=block;endFill=1;labelBackgroundColor=#FFFFFF;",
            "edge": "1",
            "parent": "1",
        },
    )
    fgeo = ET.SubElement(feedback, "mxGeometry", {"relative": "1", "as": "geometry"})
    ET.SubElement(fgeo, "mxPoint", {"x": str(src_x), "y": "830", "as": "sourcePoint"})
    ET.SubElement(fgeo, "mxPoint", {"x": str(dst_x), "y": "830", "as": "targetPoint"})
    points = ET.SubElement(fgeo, "Array", {"as": "points"})
    ET.SubElement(points, "mxPoint", {"x": str(src_x), "y": "870"})
    ET.SubElement(points, "mxPoint", {"x": str(dst_x), "y": "870"})

    ET.indent(mxfile, space="  ")
    return ET.tostring(mxfile, encoding="utf-8", xml_declaration=True).decode("utf-8")


def build_svg(spec):
    """Generates clean, scalable SVG vector graphics directly from FIGURE1_SPEC."""
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CANVAS_W} {CANVAS_H}" width="{CANVAS_W}" height="{CANVAS_H}" style="background:#F8FAFC;font-family:\'Segoe UI\',system-ui,sans-serif;">',
        '  <defs>',
        '    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%" filterUnits="userSpaceOnUse">',
        '      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>',
        '    </filter>',
        '    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB" />',
        '    </marker>',
        '    <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">',
        '      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4F46E5" />',
        '    </marker>',
        '  </defs>',
        '',
        '  <!-- Title Banner -->',
        '  <rect x="30" y="20" width="1590" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" filter="url(#shadow)"/>',
        f'  <text x="825" y="44" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">{xml_escape(spec["title"])}</text>',
        f'  <text x="825" y="64" text-anchor="middle" font-size="12" font-weight="500" fill="#64748B">{xml_escape(spec["subtitle"])}</text>',
    ]

    phases = spec["phases"]
    for idx, p in enumerate(phases):
        px, pw = p["x"], p["w"]
        parts.append("")
        parts.append(f'  <!-- {xml_escape(p["title"])} -->')
        parts.append(f'  <g transform="translate({px}, 95)">')
        parts.append(f'    <rect width="{pw}" height="735" rx="8" fill="{p["fill"]}" stroke="{p["stroke"]}" stroke-width="1.5" filter="url(#shadow)"/>')
        parts.append(f'    <rect x="10" y="10" width="{pw - 20}" height="38" rx="6" fill="{p["header_fill"]}"/>')
        parts.append(f'    <text x="{pw // 2}" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">{xml_escape(p["title"])}</text>')

        curr_y = 58
        for card in p["cards"]:
            ch = card["h"]
            card_stroke = card.get("card_stroke", p["card_stroke"])
            stroke_w = "1.8" if card.get("highlight") else "1"
            badge_fill = card.get("badge_fill", p["badge_fill"])
            badge_text = card.get("badge_text", p["badge_text"])
            badge_w = min(max(len(card["title"]) * 7 + 16, 150), pw - 36)

            parts.append(f'    <rect x="10" y="{curr_y}" width="{pw - 20}" height="{ch}" rx="6" fill="#FFFFFF" stroke="{card_stroke}" stroke-width="{stroke_w}" filter="url(#shadow)"/>')
            parts.append(f'    <rect x="18" y="{curr_y + 10}" width="{badge_w}" height="22" rx="4" fill="{badge_fill}"/>')
            parts.append(f'    <text x="24" y="{curr_y + 25}" font-size="11" font-weight="700" fill="{badge_text}">{xml_escape(card["title"])}</text>')

            line_y = curr_y + 48
            num_lines = len(card["lines"])
            step_y = 18 if (ch - 56) // max(num_lines, 1) >= 19 else 16
            for text, is_bold, color_override in card["lines"]:
                weight_attr = ' font-weight="600"' if is_bold else ""
                fill_color = color_override or ("#1E293B" if is_bold else "#475569")
                font_sz = "10.2" if len(text) > 42 else "10.8"
                parts.append(
                    f'    <text x="18" y="{line_y}" font-size="{font_sz}"{weight_attr} fill="{fill_color}">{xml_escape(text)}</text>'
                )
                line_y += step_y

            curr_y += ch + 10

        parts.append("  </g>")

        if idx < len(phases) - 1:
            next_p = phases[idx + 1]
            ax1 = px + pw
            ax2 = next_p["x"] - 5
            parts.append(f'  <line x1="{ax1}" y1="462" x2="{ax2}" y2="462" stroke="#2563EB" stroke-width="3" marker-end="url(#arrow)"/>')

    p3 = phases[2]
    p5 = phases[4]
    src_x = p5["x"] + p5["w"] // 2
    dst_x = p3["x"] + p3["w"] // 2
    mid_x = (src_x + dst_x) // 2
    parts.extend(
        [
            "",
            "  <!-- Bottom Feedback Arrow -->",
            f'  <path d="M {src_x} 830 L {src_x} 870 L {dst_x} 870 L {dst_x} 835" fill="none" stroke="#4F46E5" stroke-width="2" stroke-dasharray="6,4" marker-end="url(#arrow-purple)"/>',
            f'  <rect x="{mid_x - 180}" y="858" width="360" height="22" rx="4" fill="#FFFFFF" stroke="#C7D2FE" stroke-width="1"/>',
            f'  <text x="{mid_x}" y="873" text-anchor="middle" font-size="10" font-weight="600" fill="#4338CA">{xml_escape(spec["feedback_label"])}</text>',
            "</svg>",
        ]
    )
    return "\n".join(parts)


def build_png_from_spec(spec, out_path):
    """Fallback high-resolution PNG renderer consuming the exact same FIGURE1_SPEC."""
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), "#F8FAFC")
    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 19)
        sub_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 12)
        hdr_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 14)
        tag_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 11)
        bold_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 10)
        body_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 10)
        small_font = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 10)
    except Exception:
        title_font = sub_font = hdr_font = tag_font = bold_font = body_font = small_font = ImageFont.load_default()

    draw.rounded_rectangle([30, 20, 1620, 78], radius=8, fill="#FFFFFF", outline="#CBD5E1", width=2)
    draw.text((CANVAS_W / 2, 38), spec["title"], font=title_font, fill="#0F172A", anchor="mm")
    draw.text((CANVAS_W / 2, 60), spec["subtitle"], font=sub_font, fill="#64748B", anchor="mm")

    phases = spec["phases"]
    for idx, p in enumerate(phases):
        x, w = p["x"], p["w"]
        draw.rounded_rectangle([x, 95, x + w, 830], radius=8, fill=p["fill"], outline=p["stroke"], width=2)
        draw.rounded_rectangle([x + 10, 105, x + w - 10, 143], radius=6, fill=p["header_fill"])
        draw.text((x + w / 2, 124), p["title"], font=hdr_font, fill="#FFFFFF", anchor="mm")

        curr_y = 153
        for card in p["cards"]:
            ch = card["h"]
            card_stroke = card.get("card_stroke", p["card_stroke"])
            stroke_w = 2 if card.get("highlight") else 1
            badge_fill = card.get("badge_fill", p["badge_fill"])
            badge_text = card.get("badge_text", p["badge_text"])
            badge_w = min(max(len(card["title"]) * 7 + 16, 150), w - 36)

            draw.rounded_rectangle([x + 10, curr_y, x + w - 10, curr_y + ch], radius=6, fill="#FFFFFF", outline=card_stroke, width=stroke_w)
            draw.rounded_rectangle([x + 18, curr_y + 10, x + 18 + badge_w, curr_y + 32], radius=4, fill=badge_fill)
            draw.text((x + 24, curr_y + 21), card["title"], font=tag_font, fill=badge_text, anchor="lm")

            line_y = curr_y + 42
            step_y = 18 if (ch - 56) // max(len(card["lines"]), 1) >= 19 else 16
            for text, is_bold, color_override in card["lines"]:
                f = bold_font if is_bold else body_font
                c = color_override or ("#1E293B" if is_bold else "#475569")
                draw.text((x + 18, line_y), text, font=f, fill=c)
                line_y += step_y

            curr_y += ch + 10

        if idx < len(phases) - 1:
            next_p = phases[idx + 1]
            ax1, ax2 = x + w, next_p["x"]
            draw.line([ax1, 462, ax2 - 6, 462], fill="#2563EB", width=3)
            draw.polygon([(ax2, 462), (ax2 - 8, 457), (ax2 - 8, 467)], fill="#2563EB")

    p3 = phases[2]
    p5 = phases[4]
    src_x = p5["x"] + p5["w"] // 2
    dst_x = p3["x"] + p3["w"] // 2
    mid_x = (src_x + dst_x) // 2
    draw.line([src_x, 830, src_x, 870], fill="#4F46E5", width=2)
    draw.line([src_x, 870, dst_x, 870], fill="#4F46E5", width=2)
    draw.line([dst_x, 870, dst_x, 836], fill="#4F46E5", width=2)
    draw.polygon([(dst_x, 830), (dst_x - 5, 838), (dst_x + 5, 838)], fill="#4F46E5")
    draw.rounded_rectangle([mid_x - 180, 858, mid_x + 180, 882], radius=4, fill="#FFFFFF", outline="#C7D2FE", width=1)
    draw.text((mid_x, 870), spec["feedback_label"], font=small_font, fill="#4338CA", anchor="mm")

    img.save(out_path, "PNG", optimize=True)
    print(f"Generated PNG (Pillow fallback): {out_path} ({img.size})")


def export_png_from_svg(svg_path, png_path, spec):
    """Exports PNG directly from SVG using headless Microsoft Edge, with Pillow spec-driven fallback."""
    edge_exe = next((p for p in EDGE_PATHS if os.path.exists(p)), None)
    abs_svg = os.path.abspath(svg_path)
    abs_png = os.path.abspath(png_path)
    if edge_exe:
        svg_uri = pathlib.Path(abs_svg).as_uri()
        cmd = [
            edge_exe,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={CANVAS_W},{CANVAS_H}",
            f"--screenshot={abs_png}",
            svg_uri,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        if res.returncode == 0 and os.path.exists(abs_png):
            with Image.open(abs_png) as im:
                if im.size == (CANVAS_W, CANVAS_H):
                    print(f"Exported PNG directly from SVG via Edge headless: {png_path} ({im.size})")
                    return
                else:
                    print(f"Edge screenshot size {im.size} != {(CANVAS_W, CANVAS_H)}, resizing/fallback...")
        else:
            print(f"Edge headless failed (rc={res.returncode}): {res.stderr.strip()}")
    build_png_from_spec(spec, png_path)


def _extract_drawio_lines(drawio_path):
    tree = ET.parse(drawio_path)
    lines = []
    for cell in tree.findall(".//mxCell"):
        val = cell.attrib.get("value", "")
        if not val:
            continue
        for raw_part in re.split(r"<br\s*/?>", val, flags=re.IGNORECASE):
            cleaned = re.sub(r"<[^>]+>", "", raw_part)
            cleaned = html.unescape(cleaned).strip()
            if cleaned:
                lines.append(cleaned)
    return lines


def _extract_svg_lines(svg_path):
    tree = ET.parse(svg_path)
    lines = []
    for elem in tree.iter():
        if elem.tag.endswith("text"):
            txt = "".join(elem.itertext()).strip()
            if txt:
                lines.append(txt)
    return lines


def verify_figure1_sync(drawio_path, svg_path):
    """Asserts 100% bidirectional text parity between .drawio XML and .svg XML."""
    drawio_lines = _extract_drawio_lines(drawio_path)
    svg_lines = _extract_svg_lines(svg_path)

    drawio_set = set(drawio_lines)
    svg_set = set(svg_lines)

    missing_in_svg = sorted(drawio_set - svg_set)
    missing_in_drawio = sorted(svg_set - drawio_set)

    assert not missing_in_svg, f"Lines in .drawio missing from .svg: {missing_in_svg}"
    assert not missing_in_drawio, f"Lines in .svg missing from .drawio: {missing_in_drawio}"
    assert drawio_lines == svg_lines, (
        f"Line ordering/count mismatch between .drawio ({len(drawio_lines)}) and .svg ({len(svg_lines)})"
    )

    corpus = "\n".join(svg_lines).lower()
    assert "campus mobility" not in corpus, "Forbidden phrase 'campus mobility' found in Figure 1!"
    assert "no gps" not in corpus, "Forbidden phrase 'no GPS' found in Figure 1!"
    for n in range(1, 9):
        assert f"[{n}]" in corpus, f"Missing citation tag [{n}] in Figure 1!"

    print(
        f"FIGURE 1 SYNC AUDIT PASSED: 100% bidirectional XML parity "
        f"({len(drawio_lines)} lines identical across .drawio and .svg; citations [1]-[8] present)."
    )


if __name__ == "__main__":
    os.makedirs("figures", exist_ok=True)
    drawio_path = "figures/figure1_methodology_workflow.drawio"
    svg_path = "figures/figure1_methodology_workflow.svg"
    png_path = "figures/figure1_methodology_workflow.png"

    drawio_content = build_drawio_xml(FIGURE1_SPEC)
    with open(drawio_path, "w", encoding="utf-8") as f:
        f.write(drawio_content)
    print(f"Wrote {drawio_path}")

    svg_content = build_svg(FIGURE1_SPEC)
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"Wrote {svg_path}")

    export_png_from_svg(svg_path, png_path, FIGURE1_SPEC)
    verify_figure1_sync(drawio_path, svg_path)
