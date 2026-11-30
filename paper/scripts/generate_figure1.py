import os
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

def build_drawio_xml():
    """Generates standard uncompressed draw.io XML file."""
    mxfile = ET.Element('mxfile', {
        'host': 'app.diagrams.net',
        'modified': '2026-11-23T18:15:00.000Z',
        'agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
        'version': '21.6.8',
        'type': 'device'
    })
    diagram = ET.SubElement(mxfile, 'diagram', {
        'id': 'ourride_workflow',
        'name': 'OurRide Methodology Workflow'
    })
    model = ET.SubElement(diagram, 'mxGraphModel', {
        'dx': '1422', 'dy': '794', 'grid': '1', 'gridSize': '10',
        'guides': '1', 'tooltips': '1', 'connect': '1', 'arrows': '1',
        'fold': '1', 'page': '1', 'pageScale': '1',
        'pageWidth': '1650', 'pageHeight': '920', 'math': '0', 'shadow': '0'
    })
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', {'id': '0'})
    ET.SubElement(root, 'mxCell', {'id': '1', 'parent': '0'})

    # Title Banner
    title_cell = ET.SubElement(root, 'mxCell', {
        'id': 'title',
        'value': '&lt;b style="font-size:18px;"&gt;OurRide Research Methodology Workflow&lt;/b&gt;&lt;br&gt;&lt;span style="font-size:12px;color:#475569;"&gt;From Youth Community Errand-Mobility Context Scoping to Empirical Qualitative Evaluation across SDGs&lt;/span&gt;',
        'style': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#F8FAFC;strokeColor=#CBD5E1;fontFamily=Helvetica;align=center;',
        'vertex': '1',
        'parent': '1'
    })
    ET.SubElement(title_cell, 'mxGeometry', {'x': '40', 'y': '20', 'width': '1570', 'height': '55', 'as': 'geometry'})

    phases = [
        {
            'id': 'p1', 'title': 'Phase 1: Context Scoping',
            'x': 40, 'y': 95, 'w': 285, 'h': 720,
            'fill': '#EFF6FF', 'stroke': '#3B82F6', 'header_fill': '#2563EB',
            'items': [
                ('1.1 Community Mobility Needs', 'Focus on urban youth & student community; fragmented public transit; high rickshaw / rideshare expenses for repeated errand trips.'),
                ('1.2 Errand-Running Use Case', 'Need for flexible, multi-stop short errand mobility; failure of corporate e-scooters (SKOOT: fragile build, main road bans, surge pricing).'),
                ('1.3 Idle-Capacity Opportunity', 'Privately owned two-wheelers sit idle for 4–6 hours daily during study/work; untapped community resource for sustainable access.')
            ]
        },
        {
            'id': 'p2', 'title': 'Phase 2: Requirements Spec',
            'x': 360, 'y': 95, 'w': 285, 'h': 720,
            'fill': '#EEF2FF', 'stroke': '#6366F1', 'header_fill': '#4F46E5',
            'items': [
                ('2.1 Engineering Framework', 'Software requirements specification aligned with IEEE Std 830; systematic functional and non-functional decomposition.'),
                ('2.2 Multi-Stakeholder Roles', 'Three distinct marketplace agents:\n• Owners: Asset security & returns\n• Renters: Affordable errand access\n• Passengers: Safe peer rides'),
                ('2.3 Core Design Tensions', 'Balancing owner theft anxiety vs renter privacy; resolving deposit requirements vs barrier to entry; elective vs mandatory trip chaining.')
            ]
        },
        {
            'id': 'p3', 'title': 'Phase 3: Sustainability Mechanisms',
            'x': 680, 'y': 95, 'w': 305, 'h': 720,
            'fill': '#ECFDF5', 'stroke': '#10B981', 'header_fill': '#059669',
            'items': [
                ('M1: Idle-Window Listing', 'Weekly recurring availability aligned to owner work/study schedule; converts idle vehicles into community assets (SDG 12.2).'),
                ('M2: Transparent Pricing', 'Base hourly rate + explicit wear-and-tear fee; depreciation visibility; zero platform commission on peer earnings (SDG 8.3).'),
                ('M3: Elective Trip Chaining', 'Renters accept or counter-offer passenger rides along errand routes; micro-income offsets rental; elective for safety (SDG 8.3, 11.2).'),
                ('M4: Session-Scoped GPS & Geofencing', 'Active GPS tracking strictly bounded to active rental; 10 km geofence boundary & audible breach alarm; ZERO pre/post surveillance; pre/post photo verification (SDG 10.2, 11.2).')
            ]
        },
        {
            'id': 'p4', 'title': 'Phase 4: Prototype Iterations',
            'x': 1020, 'y': 95, 'w': 285, 'h': 720,
            'fill': '#FFFBEB', 'stroke': '#F59E0B', 'header_fill': '#D97706',
            'items': [
                ('4.1 Research through Design', 'Progressive Web App (React 18 + FastAPI + Supabase Realtime); iterative artifact construction for HCI inquiry.'),
                ('4.2 Prototype Screens (Fig. 2)', '• (a) Owner dashboard (listings/requests)\n• (b) Renter dashboard (search/book)\n• (c) Passenger ride confirmation\n• (d) Booking chat & privacy notice\n• (e) Realtime tracker & geofence'),
                ('4.3 Safety & Security Implementation', 'Government driver license check; mandatory pre/post condition media; browser Web Audio geofence alarm.')
            ]
        },
        {
            'id': 'p5', 'title': 'Phase 5: Empirical Evaluation',
            'x': 1340, 'y': 95, 'w': 270, 'h': 720,
            'fill': '#FAF5FF', 'stroke': '#8B5CF6', 'header_fill': '#7C3AED',
            'items': [
                ('5.1 Formative Interviews', 'Contextual semi-structured interviews with 4 diverse participants (P1: Owner, P2: Renter, P3: Passenger, P4: Owner).'),
                ('5.2 Empirical Findings', '• P1/P4: Live GPS & deposit mandatory\n• P2: Rickshaw burden; SKOOT failure; trip-chaining enthusiasm\n• P3: Refusal of mandatory rides ("safety first")'),
                ('5.3 Tri-Pillar Impact', 'Economic: Decent peer work (SDG 8)\nSocial: Safe, inclusive transit (SDG 10, 11)\nEnvironmental: Asset efficiency without new manufacturing (SDG 12).')
            ]
        }
    ]

    for p in phases:
        # Phase container
        container = ET.SubElement(root, 'mxCell', {
            'id': p['id'],
            'value': '',
            'style': f"rounded=1;whiteSpace=wrap;html=1;fillColor={p['fill']};strokeColor={p['stroke']};strokeWidth=1.5;verticalAlign=top;arcSize=4;",
            'vertex': '1',
            'parent': '1'
        })
        ET.SubElement(container, 'mxGeometry', {'x': str(p['x']), 'y': str(p['y']), 'width': str(p['w']), 'height': str(p['h']), 'as': 'geometry'})

        # Header banner
        header = ET.SubElement(root, 'mxCell', {
            'id': f"{p['id']}_hdr",
            'value': f"&lt;b style=\"font-size:13px;color:#FFFFFF;\"&gt;{p['title']}&lt;/b&gt;",
            'style': f"rounded=1;whiteSpace=wrap;html=1;fillColor={p['header_fill']};strokeColor=none;align=center;arcSize=10;",
            'vertex': '1',
            'parent': '1'
        })
        ET.SubElement(header, 'mxGeometry', {'x': str(p['x'] + 10), 'y': str(p['y'] + 10), 'width': str(p['w'] - 20), 'height': '36', 'as': 'geometry'})

        # Item boxes
        curr_y = p['y'] + 56
        for idx, (ititle, idesc) in enumerate(p['items']):
            box_h = 195 if len(p['items']) == 3 else 145
            if p['id'] == 'p3' and idx == 3: # mechanism 4 is prominent
                box_h = 165
            elif p['id'] == 'p3':
                box_h = 135

            item_cell = ET.SubElement(root, 'mxCell', {
                'id': f"{p['id']}_it{idx}",
                'value': f"&lt;b style=\"color:#0F172A;font-size:11px;\"&gt;{ititle}&lt;/b&gt;&lt;br&gt;&lt;span style=\"color:#334155;font-size:10px;line-height:1.3;\"&gt;{idesc.replace(chr(10), '&lt;br&gt;')}&lt;/span&gt;",
                'style': 'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#CBD5E1;align=left;spacingLeft=8;spacingRight=8;arcSize=6;',
                'vertex': '1',
                'parent': '1'
            })
            ET.SubElement(item_cell, 'mxGeometry', {'x': str(p['x'] + 10), 'y': str(curr_y), 'width': str(p['w'] - 20), 'height': str(box_h), 'as': 'geometry'})
            curr_y += box_h + 10

    # Connecting Arrows between phases
    arrow_links = [('p1', 'p2', 325, 450, 360, 450),
                   ('p2', 'p3', 645, 450, 680, 450),
                   ('p3', 'p4', 985, 450, 1020, 450),
                   ('p4', 'p5', 1305, 450, 1340, 450)]

    for idx, (src, dst, x1, y1, x2, y2) in enumerate(arrow_links):
        edge = ET.SubElement(root, 'mxCell', {
            'id': f"arrow_{idx}",
            'value': '',
            'style': 'edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#2563EB;strokeWidth=2.5;endArrow=block;endFill=1;',
            'edge': '1',
            'parent': '1'
        })
        geo = ET.SubElement(edge, 'mxGeometry', {'relative': '1', 'as': 'geometry'})
        ET.SubElement(geo, 'mxPoint', {'x': str(x1), 'y': str(y1), 'as': 'sourcePoint'})
        ET.SubElement(geo, 'mxPoint', {'x': str(x2), 'y': str(y2), 'as': 'targetPoint'})

    # Feedback Loop arrow at bottom
    feedback = ET.SubElement(root, 'mxCell', {
        'id': 'feedback_loop',
        'value': '&lt;b style="font-size:10px;color:#4F46E5;"&gt;Empirical qualitative feedback informing iterative mechanism refinement &amp; trust thresholds&lt;/b&gt;',
        'style': 'edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;strokeColor=#4F46E5;strokeWidth=1.8;dashed=1;endArrow=block;endFill=1;labelBackgroundColor=#FFFFFF;',
        'edge': '1',
        'parent': '1'
    })
    fgeo = ET.SubElement(feedback, 'mxGeometry', {'relative': '1', 'as': 'geometry'})
    ET.SubElement(fgeo, 'mxPoint', {'x': '1475', 'y': '815', 'as': 'sourcePoint'})
    ET.SubElement(fgeo, 'mxPoint', {'x': '830', 'y': '815', 'as': 'targetPoint'})
    points = ET.SubElement(fgeo, 'Array', {'as': 'points'})
    ET.SubElement(points, 'mxPoint', {'x': '1475', 'y': '850'})
    ET.SubElement(points, 'mxPoint', {'x': '830', 'y': '850'})

    return ET.tostring(mxfile, encoding='utf-8').decode('utf-8')

def build_svg():
    """Generates clean, scalable SVG vector graphics."""
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1650 930" width="1650" height="930" style="background:#F8FAFC;font-family:'Segoe UI',system-ui,sans-serif;">
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#2563EB" />
    </marker>
    <marker id="arrow-purple" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#4F46E5" />
    </marker>
  </defs>

  <!-- Title Banner -->
  <rect x="30" y="20" width="1590" height="58" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="825" y="44" text-anchor="middle" font-size="19" font-weight="700" fill="#0F172A">OurRide Research Methodology Workflow: From Context Scoping to Empirical Evaluation</text>
  <text x="825" y="64" text-anchor="middle" font-size="12" font-weight="500" fill="#64748B">A Design-Led, Requirements-Driven Approach Addressing Local Errand Mobility and UN Sustainable Development Goals</text>

  <!-- PHASE 1 -->
  <g transform="translate(30, 95)">
    <rect width="295" height="735" rx="8" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="10" y="10" width="275" height="38" rx="6" fill="#2563EB"/>
    <text x="147" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">Phase 1: Context Scoping</text>
    
    <!-- Item 1.1 -->
    <rect x="10" y="58" width="275" height="205" rx="6" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="68" width="160" height="22" rx="4" fill="#DBEAFE"/>
    <text x="24" y="83" font-size="11" font-weight="700" fill="#1E40AF">1.1 Community Mobility Needs</text>
    <text x="18" y="108" font-size="11" font-weight="600" fill="#1E293B">• Youth &amp; student demographic</text>
    <text x="18" y="126" font-size="11" fill="#475569">  Targeting university / youth community</text>
    <text x="18" y="142" font-size="11" fill="#475569">  in dense Dhaka suburban hubs</text>
    <text x="18" y="164" font-size="11" font-weight="600" fill="#1E293B">• Public transit fragmentation</text>
    <text x="18" y="182" font-size="11" fill="#475569">  High expense of formal ride-hailing;</text>
    <text x="18" y="198" font-size="11" fill="#475569">  rickshaw unpredictability &amp; delays</text>
    <text x="18" y="218" font-size="11" font-weight="600" fill="#1E293B">• Literature anchor: [1], [2]</text>

    <!-- Item 1.2 -->
    <rect x="10" y="275" width="275" height="220" rx="6" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="285" width="165" height="22" rx="4" fill="#DBEAFE"/>
    <text x="24" y="300" font-size="11" font-weight="700" fill="#1E40AF">1.2 Errand-Running Mobility</text>
    <text x="18" y="325" font-size="11" font-weight="600" fill="#1E293B">• The Short-Hop Transit Trap</text>
    <text x="18" y="343" font-size="11" fill="#475569">  Cumulative cost burden of repeated</text>
    <text x="18" y="359" font-size="11" fill="#475569">  rickshaw hailing for grocery/banking</text>
    <text x="18" y="381" font-size="11" font-weight="600" fill="#1E293B">• Failure of Corporate E-Scooters</text>
    <text x="18" y="399" font-size="11" fill="#475569">  Dockless e-scooters (SKOOT) failed:</text>
    <text x="18" y="415" font-size="11" fill="#475569">  fragile plastic build, main road bans,</text>
    <text x="18" y="431" font-size="11" fill="#475569">  and surge pricing (2–4 BDT/min)</text>
    <text x="18" y="453" font-size="11" font-weight="600" fill="#1E293B">• Empirical grounding: P2 findings</text>

    <!-- Item 1.3 -->
    <rect x="10" y="507" width="275" height="215" rx="6" fill="#FFFFFF" stroke="#DBEAFE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="517" width="170" height="22" rx="4" fill="#DBEAFE"/>
    <text x="24" y="532" font-size="11" font-weight="700" fill="#1E40AF">1.3 Idle-Capacity Opportunity</text>
    <text x="18" y="557" font-size="11" font-weight="600" fill="#1E293B">• Asset Underutilization</text>
    <text x="18" y="575" font-size="11" fill="#475569">  Privately owned two-wheelers sit</text>
    <text x="18" y="591" font-size="11" fill="#475569">  idle 4–6 hours daily during classes/work</text>
    <text x="18" y="613" font-size="11" font-weight="600" fill="#1E293B">• Sharing Economy Framing [3]</text>
    <text x="18" y="631" font-size="11" fill="#475569">  Unlocking physical idle capacity as</text>
    <text x="18" y="647" font-size="11" fill="#475569">  shared community resources</text>
    <text x="18" y="669" font-size="11" font-weight="600" fill="#1E293B">• Sustainable HCI &amp; SDGs [4]</text>
    <text x="18" y="687" font-size="11" fill="#475569">  Decent work (8), Transit (11), Use (12)</text>
  </g>

  <!-- Arrow P1 -> P2 -->
  <line x1="325" y1="462" x2="350" y2="462" stroke="#2563EB" stroke-width="3" marker-end="url(#arrow)"/>

  <!-- PHASE 2 -->
  <g transform="translate(355, 95)">
    <rect width="295" height="735" rx="8" fill="#EEF2FF" stroke="#A5B4FC" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="10" y="10" width="275" height="38" rx="6" fill="#4F46E5"/>
    <text x="147" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">Phase 2: Requirements Spec</text>

    <!-- Item 2.1 -->
    <rect x="10" y="58" width="275" height="205" rx="6" fill="#FFFFFF" stroke="#E0E7FF" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="68" width="170" height="22" rx="4" fill="#E0E7FF"/>
    <text x="24" y="83" font-size="11" font-weight="700" fill="#3730A3">2.1 Engineering Framework</text>
    <text x="18" y="108" font-size="11" font-weight="600" fill="#1E293B">• IEEE Std 830 Specification</text>
    <text x="18" y="126" font-size="11" fill="#475569">  Systematic software requirements</text>
    <text x="18" y="142" font-size="11" fill="#475569">  specifications for multi-actor platform</text>
    <text x="18" y="164" font-size="11" font-weight="600" fill="#1E293B">• Tri-Party Marketplace</text>
    <text x="18" y="182" font-size="11" fill="#475569">  Formal requirements covering Owners,</text>
    <text x="18" y="198" font-size="11" fill="#475569">  Hourly Renters, and Hop Passengers</text>
    <text x="18" y="218" font-size="11" font-weight="600" fill="#1E293B">• Methodological anchor: [5]</text>

    <!-- Item 2.2 -->
    <rect x="10" y="275" width="275" height="220" rx="6" fill="#FFFFFF" stroke="#E0E7FF" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="285" width="180" height="22" rx="4" fill="#E0E7FF"/>
    <text x="24" y="300" font-size="11" font-weight="700" fill="#3730A3">2.2 Stakeholder Requirements</text>
    <text x="18" y="325" font-size="11" font-weight="600" fill="#1E293B">• Vehicle Owners (P1, P4)</text>
    <text x="18" y="343" font-size="11" fill="#475569">  Theft anxiety mitigation, security deposit,</text>
    <text x="18" y="359" font-size="11" fill="#475569">  driving license verification, live tracking</text>
    <text x="18" y="381" font-size="11" font-weight="600" fill="#1E293B">• Hourly Renters (P2)</text>
    <text x="18" y="399" font-size="11" fill="#475569">  Affordable rates, sturdy vehicle for goods,</text>
    <text x="18" y="415" font-size="11" fill="#475569">  optional passenger ride-chaining income</text>
    <text x="18" y="437" font-size="11" font-weight="600" fill="#1E293B">• Hop Passengers (P3)</text>
    <text x="18" y="455" font-size="11" fill="#475569">  Trusted peer riders, fair negotiable fare</text>

    <!-- Item 2.3 -->
    <rect x="10" y="507" width="275" height="215" rx="6" fill="#FFFFFF" stroke="#E0E7FF" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="517" width="165" height="22" rx="4" fill="#E0E7FF"/>
    <text x="24" y="532" font-size="11" font-weight="700" fill="#3730A3">2.3 Tension Identification</text>
    <text x="18" y="557" font-size="11" font-weight="600" fill="#1E293B">• Asset Protection vs Surveillance</text>
    <text x="18" y="575" font-size="11" fill="#475569">  Owners demand tracking; renters fear</text>
    <text x="18" y="591" font-size="11" fill="#475569">  invasive off-trip location tracking</text>
    <text x="18" y="613" font-size="11" font-weight="600" fill="#1E293B">• Trip Chaining Heterogeneity</text>
    <text x="18" y="631" font-size="11" fill="#475569">  P2 embraces passenger rides ("great deal");</text>
    <text x="18" y="647" font-size="11" fill="#475569">  P3 strictly refuses ("safety first")</text>
    <text x="18" y="669" font-size="11" font-weight="600" fill="#1E293B">• Design Resolution: Elective Rides</text>
    <text x="18" y="687" font-size="11" fill="#475569">  Trip chaining must be strictly elective</text>
  </g>

  <!-- Arrow P2 -> P3 -->
  <line x1="650" y1="462" x2="675" y2="462" stroke="#2563EB" stroke-width="3" marker-end="url(#arrow)"/>

  <!-- PHASE 3 -->
  <g transform="translate(680, 95)">
    <rect width="320" height="735" rx="8" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="10" y="10" width="300" height="38" rx="6" fill="#059669"/>
    <text x="160" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">Phase 3: Sustainability Mechanisms</text>

    <!-- M1 -->
    <rect x="10" y="58" width="300" height="145" rx="6" fill="#FFFFFF" stroke="#D1FAE5" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="68" width="180" height="22" rx="4" fill="#D1FAE5"/>
    <text x="24" y="83" font-size="11" font-weight="700" fill="#065F46">M1: Idle-Window Listing</text>
    <text x="18" y="106" font-size="11" fill="#475569">• Weekly recurring availability schedules</text>
    <text x="18" y="124" font-size="11" fill="#475569">• Synchronized to class / study hours [3]</text>
    <text x="18" y="142" font-size="11" fill="#475569">• Multiplies utility per vehicle (SDG 12.2)</text>
    <text x="18" y="160" font-size="11" font-weight="600" fill="#047857">Outcome: Reduces community vehicle demand</text>

    <!-- M2 -->
    <rect x="10" y="213" width="300" height="145" rx="6" fill="#FFFFFF" stroke="#D1FAE5" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="223" width="170" height="22" rx="4" fill="#D1FAE5"/>
    <text x="24" y="238" font-size="11" font-weight="700" fill="#065F46">M2: Transparent Pricing</text>
    <text x="18" y="261" font-size="11" fill="#475569">• Base hourly rental rate + separate wear fee</text>
    <text x="18" y="279" font-size="11" fill="#475569">• Makes vehicle depreciation explicit [6]</text>
    <text x="18" y="297" font-size="11" fill="#475569">• Commission-free peer financial returns</text>
    <text x="18" y="315" font-size="11" font-weight="600" fill="#047857">Outcome: Fair, sustained peer earnings (SDG 8.3)</text>

    <!-- M3 -->
    <rect x="10" y="368" width="300" height="150" rx="6" fill="#FFFFFF" stroke="#D1FAE5" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="378" width="180" height="22" rx="4" fill="#D1FAE5"/>
    <text x="24" y="393" font-size="11" font-weight="700" fill="#065F46">M3: Elective Trip Chaining</text>
    <text x="18" y="416" font-size="11" fill="#475569">• Renters accept / counter passenger hops [7]</text>
    <text x="18" y="434" font-size="11" fill="#475569">• Subsidizes rental expense for errand-runners</text>
    <text x="18" y="452" font-size="11" fill="#475569">• Strictly elective to respect risk tolerances</text>
    <text x="18" y="470" font-size="11" font-weight="600" fill="#047857">Outcome: Higher occupancy &amp; micro-income (SDG 8, 11)</text>

    <!-- M4 -->
    <rect x="10" y="528" width="300" height="194" rx="6" fill="#FFFFFF" stroke="#10B981" stroke-width="1.8" filter="url(#shadow)"/>
    <rect x="18" y="538" width="250" height="22" rx="4" fill="#10B981"/>
    <text x="24" y="553" font-size="11" font-weight="700" fill="#FFFFFF">M4: Session-Scoped GPS &amp; Geofencing</text>
    <text x="18" y="576" font-size="11" font-weight="600" fill="#065F46">• Active GPS strictly during rental session</text>
    <text x="18" y="594" font-size="11" fill="#475569">• Supabase Realtime WebSocket broadcast</text>
    <text x="18" y="612" font-size="11" fill="#475569">• 10 km geofence boundary &amp; audio breach alarm</text>
    <text x="18" y="630" font-size="11" font-weight="600" fill="#065F46">• ZERO pre-trip or post-trip surveillance</text>
    <text x="18" y="648" font-size="11" fill="#475569">• Mandatory pre/post photo-video baseline</text>
    <text x="18" y="666" font-size="11" font-weight="700" fill="#047857">Outcome: Asset protection + Renter privacy (SDG 10, 11)</text>
  </g>

  <!-- Arrow P3 -> P4 -->
  <line x1="1000" y1="462" x2="1025" y2="462" stroke="#2563EB" stroke-width="3" marker-end="url(#arrow)"/>

  <!-- PHASE 4 -->
  <g transform="translate(1030, 95)">
    <rect width="285" height="735" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="10" y="10" width="265" height="38" rx="6" fill="#D97706"/>
    <text x="142" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">Phase 4: Prototype Iterations</text>

    <!-- Item 4.1 -->
    <rect x="10" y="58" width="265" height="195" rx="6" fill="#FFFFFF" stroke="#FEF3C7" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="68" width="165" height="22" rx="4" fill="#FEF3C7"/>
    <text x="24" y="83" font-size="11" font-weight="700" fill="#92400E">4.1 Research through Design</text>
    <text x="18" y="108" font-size="11" font-weight="600" fill="#1E293B">• Full-Stack PWA Architecture</text>
    <text x="18" y="126" font-size="11" fill="#475569">  React 18 frontend + FastAPI backend</text>
    <text x="18" y="142" font-size="11" fill="#475569">  + SQLite / Supabase database</text>
    <text x="18" y="164" font-size="11" font-weight="600" fill="#1E293B">• Realtime WebSocket Layer</text>
    <text x="18" y="182" font-size="11" fill="#475569">  Supabase Realtime for live tracking</text>
    <text x="18" y="198" font-size="11" fill="#475569">  and booking event synchronization</text>

    <!-- Item 4.2 -->
    <rect x="10" y="263" width="265" height="235" rx="6" fill="#FFFFFF" stroke="#FEF3C7" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="273" width="170" height="22" rx="4" fill="#FEF3C7"/>
    <text x="24" y="288" font-size="11" font-weight="700" fill="#92400E">4.2 Prototype Screens (Fig. 2)</text>
    <text x="18" y="313" font-size="11" font-weight="600" fill="#1E293B">• (a) Owner Dashboard</text>
    <text x="18" y="329" font-size="11" fill="#475569">  Schedules, listings, booking approvals</text>
    <text x="18" y="347" font-size="11" font-weight="600" fill="#1E293B">• (b) Renter Dashboard</text>
    <text x="18" y="363" font-size="11" fill="#475569">  Vehicle search, hourly booking, errands</text>
    <text x="18" y="381" font-size="11" font-weight="600" fill="#1E293B">• (c) Passenger Confirmed Ride</text>
    <text x="18" y="397" font-size="11" fill="#475569">  Negotiated fare &amp; verified peer identity</text>
    <text x="18" y="415" font-size="11" font-weight="600" fill="#1E293B">• (d) Booking-Scoped Chat</text>
    <text x="18" y="431" font-size="11" fill="#475569">  Credential privacy warning banner</text>
    <text x="18" y="449" font-size="11" font-weight="600" fill="#1E293B">• (e) Realtime Tracker Map</text>
    <text x="18" y="465" font-size="11" fill="#475569">  Leaflet radius map &amp; geofence alert</text>

    <!-- Item 4.3 -->
    <rect x="10" y="508" width="265" height="214" rx="6" fill="#FFFFFF" stroke="#FEF3C7" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="518" width="165" height="22" rx="4" fill="#FEF3C7"/>
    <text x="24" y="533" font-size="11" font-weight="700" fill="#92400E">4.3 Security Implementation</text>
    <text x="18" y="558" font-size="11" font-weight="600" fill="#1E293B">• Driver License Verification</text>
    <text x="18" y="576" font-size="11" fill="#475569">  Mandatory legal vetting before rental</text>
    <text x="18" y="598" font-size="11" font-weight="600" fill="#1E293B">• Pre/Post Condition Media</text>
    <text x="18" y="616" font-size="11" fill="#475569">  Eliminates disputes over damage</text>
    <text x="18" y="638" font-size="11" font-weight="600" fill="#1E293B">• Web Audio API Alarm</text>
    <text x="18" y="656" font-size="11" fill="#475569">  Immediate audible notification upon</text>
    <text x="18" y="672" font-size="11" fill="#475569">  geofence perimeter breach</text>
  </g>

  <!-- Arrow P4 -> P5 -->
  <line x1="1315" y1="462" x2="1340" y2="462" stroke="#2563EB" stroke-width="3" marker-end="url(#arrow)"/>

  <!-- PHASE 5 -->
  <g transform="translate(1345, 95)">
    <rect width="275" height="735" rx="8" fill="#FAF5FF" stroke="#DDD6FE" stroke-width="1.5" filter="url(#shadow)"/>
    <rect x="10" y="10" width="255" height="38" rx="6" fill="#7C3AED"/>
    <text x="137" y="34" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">Phase 5: Empirical Evaluation</text>

    <!-- Item 5.1 -->
    <rect x="10" y="58" width="255" height="195" rx="6" fill="#FFFFFF" stroke="#EDE9FE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="68" width="160" height="22" rx="4" fill="#EDE9FE"/>
    <text x="24" y="83" font-size="11" font-weight="700" fill="#5B21B6">5.1 Qualitative Study</text>
    <text x="18" y="108" font-size="11" font-weight="600" fill="#1E293B">• Formative Interviews (P1–P4)</text>
    <text x="18" y="126" font-size="11" fill="#475569">  In-depth contextual inquiries with</text>
    <text x="18" y="142" font-size="11" fill="#475569">  owners, renters, and passengers</text>
    <text x="18" y="164" font-size="11" font-weight="600" fill="#1E293B">• Thematic Analysis</text>
    <text x="18" y="182" font-size="11" fill="#475569">  Empirical stakeholder tension</text>
    <text x="18" y="198" font-size="11" fill="#475569">  and behavioral validation</text>

    <!-- Item 5.2 -->
    <rect x="10" y="263" width="255" height="235" rx="6" fill="#FFFFFF" stroke="#EDE9FE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="273" width="155" height="22" rx="4" fill="#EDE9FE"/>
    <text x="24" y="288" font-size="11" font-weight="700" fill="#5B21B6">5.2 Empirical Findings</text>
    <text x="18" y="313" font-size="11" font-weight="600" fill="#1E293B">• P1, P4 (Owners):</text>
    <text x="18" y="329" font-size="11" fill="#475569">  Live GPS, license &amp; deposit mandatory</text>
    <text x="18" y="347" font-size="11" font-weight="600" fill="#1E293B">• P2 (Renter):</text>
    <text x="18" y="363" font-size="11" fill="#475569">  Rickshaw cost fatigue; SKOOT failure;</text>
    <text x="18" y="379" font-size="11" fill="#475569">  trip-chaining seen as a "great deal"</text>
    <text x="18" y="397" font-size="11" font-weight="600" fill="#1E293B">• P3 (Passenger):</text>
    <text x="18" y="413" font-size="11" fill="#475569">  Rejection of commercial reckless riders;</text>
    <text x="18" y="429" font-size="11" fill="#475569">  refusal to carry others ("safety first")</text>

    <!-- Item 5.3 -->
    <rect x="10" y="508" width="255" height="214" rx="6" fill="#FFFFFF" stroke="#EDE9FE" stroke-width="1" filter="url(#shadow)"/>
    <rect x="18" y="518" width="150" height="22" rx="4" fill="#EDE9FE"/>
    <text x="24" y="533" font-size="11" font-weight="700" fill="#5B21B6">5.3 Tri-Pillar Impact [8]</text>
    <text x="18" y="558" font-size="11" font-weight="600" fill="#1E293B">• Economic Pillar (SDG 8.3)</text>
    <text x="18" y="574" font-size="11" fill="#475569">  Commission-free peer earnings</text>
    <text x="18" y="594" font-size="11" font-weight="600" fill="#1E293B">• Social Pillar (SDG 10.2, 11.2)</text>
    <text x="18" y="610" font-size="11" fill="#475569">  Affordable youth community transit</text>
    <text x="18" y="630" font-size="11" font-weight="600" fill="#1E293B">• Environmental Pillar (SDG 12.2)</text>
    <text x="18" y="646" font-size="11" fill="#475569">  Vehicle utility maximization without</text>
    <text x="18" y="662" font-size="11" fill="#475569">  additional fleet manufacturing</text>
  </g>

  <!-- Bottom Feedback Arrow -->
  <path d="M 1482 830 L 1482 870 L 840 870 L 840 835" fill="none" stroke="#4F46E5" stroke-width="2" stroke-dasharray="6,4" marker-end="url(#arrow-purple)"/>
  <rect x="1000" y="858" width="320" height="22" rx="4" fill="#FFFFFF" stroke="#C7D2FE" stroke-width="1"/>
  <text x="1160" y="873" text-anchor="middle" font-size="10" font-weight="600" fill="#4338CA">Empirical qualitative feedback informing iterative mechanism refinement</text>
</svg>'''
    return svg

def build_png_from_layout(out_path):
    """Draws high-resolution PNG using PIL matching the SVG layout."""
    W, H = 1650, 930
    img = Image.new('RGB', (W, H), '#F8FAFC')
    draw = ImageDraw.Draw(img)

    # Load system fonts
    try:
        title_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 20)
        sub_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 12)
        hdr_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 14)
        tag_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 11)
        bold_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 11)
        body_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 11)
        small_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 10)
    except Exception:
        title_font = sub_font = hdr_font = tag_font = bold_font = body_font = small_font = ImageFont.load_default()

    # Title Banner
    draw.rounded_rectangle([30, 20, 1620, 78], radius=8, fill='#FFFFFF', outline='#CBD5E1', width=2)
    draw.text((W/2, 38), "OurRide Research Methodology Workflow: From Context Scoping to Empirical Evaluation", font=title_font, fill='#0F172A', anchor='mm')
    draw.text((W/2, 60), "A Design-Led, Requirements-Driven Approach Addressing Local Errand Mobility and UN Sustainable Development Goals", font=sub_font, fill='#64748B', anchor='mm')

    phases = [
        {
            'title': 'Phase 1: Context Scoping', 'x': 30, 'w': 295,
            'fill': '#EFF6FF', 'stroke': '#93C5FD', 'hdr_fill': '#2563EB',
            'cards': [
                ('1.1 Community Mobility Needs', '#DBEAFE', '#1E40AF', [
                    ('• Youth & student demographic', True),
                    ('  Targeting youth community in Dhaka', False),
                    ('• Public transit fragmentation', True),
                    ('  High expense of formal ride-hailing;', False),
                    ('  rickshaw unpredictability & delays', False),
                    ('• Literature anchor: [1], [2]', True)
                ]),
                ('1.2 Errand-Running Mobility', '#DBEAFE', '#1E40AF', [
                    ('• The Short-Hop Transit Trap', True),
                    ('  Cumulative cost of repeated rickshaw', False),
                    ('  hailing for local errands (P2)', False),
                    ('• Failure of Corporate E-Scooters', True),
                    ('  SKOOT failed: fragile build, main road', False),
                    ('  bans, surge rates (2-4 BDT/min)', False),
                    ('• Empirical grounding: P2 findings', True)
                ]),
                ('1.3 Idle-Capacity Opportunity', '#DBEAFE', '#1E40AF', [
                    ('• Asset Underutilization', True),
                    ('  Privately owned two-wheelers sit', False),
                    ('  idle 4-6 hours daily during study/work', False),
                    ('• Sharing Economy Framing [3]', True),
                    ('  Unlocking physical idle capacity', False),
                    ('• Sustainable HCI & SDGs [4]', True),
                    ('  Decent work (8), Transit (11), Use (12)', False)
                ])
            ]
        },
        {
            'title': 'Phase 2: Requirements Spec', 'x': 355, 'w': 295,
            'fill': '#EEF2FF', 'stroke': '#A5B4FC', 'hdr_fill': '#4F46E5',
            'cards': [
                ('2.1 Engineering Framework', '#E0E7FF', '#3730A3', [
                    ('• IEEE Std 830 Specification', True),
                    ('  Systematic software requirements', False),
                    ('  specifications for multi-actor platform', False),
                    ('• Tri-Party Marketplace', True),
                    ('  Formal requirements covering Owners,', False),
                    ('  Hourly Renters, and Hop Passengers', False),
                    ('• Methodological anchor: [5]', True)
                ]),
                ('2.2 Stakeholder Requirements', '#E0E7FF', '#3730A3', [
                    ('• Vehicle Owners (P1, P4)', True),
                    ('  Theft anxiety, security deposit,', False),
                    ('  license verification, live tracking', False),
                    ('• Hourly Renters (P2)', True),
                    ('  Affordable rates, sturdy build,', False),
                    ('  optional passenger ride-chaining', False),
                    ('• Hop Passengers (P3)', True),
                    ('  Trusted peer riders, fair agreed fare', False)
                ]),
                ('2.3 Tension Identification', '#E0E7FF', '#3730A3', [
                    ('• Asset Protection vs Surveillance', True),
                    ('  Owners want tracking; renters fear', False),
                    ('  invasive off-trip location tracking', False),
                    ('• Trip Chaining Heterogeneity', True),
                    ('  P2 embraces passenger rides ("great deal");', False),
                    ('  P3 strictly refuses ("safety first")', False),
                    ('• Design: Elective Rides (Not Mandated)', True)
                ])
            ]
        },
        {
            'title': 'Phase 3: Sustainability Mechanisms', 'x': 680, 'w': 320,
            'fill': '#ECFDF5', 'stroke': '#6EE7B7', 'hdr_fill': '#059669',
            'cards': [
                ('M1: Idle-Window Listing', '#D1FAE5', '#065F46', [
                    ('• Weekly recurring availability schedules', False),
                    ('• Synchronized to class/study hours [3]', False),
                    ('• Multiplies utility per vehicle (SDG 12.2)', False),
                    ('Outcome: Reduces community vehicle demand', True)
                ]),
                ('M2: Transparent Pricing', '#D1FAE5', '#065F46', [
                    ('• Hourly rate + separate wear fee [6]', False),
                    ('• Makes vehicle depreciation visible', False),
                    ('• Zero platform commission on peer earnings', False),
                    ('Outcome: Fair peer earnings (SDG 8.3)', True)
                ]),
                ('M3: Elective Trip Chaining', '#D1FAE5', '#065F46', [
                    ('• Renters accept/counter-offer hops [7]', False),
                    ('• Subsidizes rental for errand-runners', False),
                    ('• Strictly elective for safety & comfort', False),
                    ('Outcome: Higher occupancy & income (SDG 8, 11)', True)
                ]),
                ('M4: Session-Scoped GPS & Geofencing', '#10B981', '#FFFFFF', [
                    ('• Active GPS strictly during rental session', True),
                    ('• Supabase Realtime WebSocket broadcast', False),
                    ('• 10 km geofence boundary & audio breach alarm', False),
                    ('• ZERO pre-trip or post-trip surveillance', True),
                    ('• Mandatory pre/post condition media', False),
                    ('Outcome: Asset protection + Renter privacy (SDG 10,11)', True)
                ])
            ]
        },
        {
            'title': 'Phase 4: Prototype Iterations', 'x': 1030, 'w': 285,
            'fill': '#FFFBEB', 'stroke': '#FDE68A', 'hdr_fill': '#D97706',
            'cards': [
                ('4.1 Research through Design', '#FEF3C7', '#92400E', [
                    ('• Full-Stack PWA Architecture', True),
                    ('  React 18 frontend + FastAPI backend', False),
                    ('  + SQLite / Supabase database', False),
                    ('• Realtime WebSocket Layer', True),
                    ('  Live tracking & booking event sync', False)
                ]),
                ('4.2 Prototype Screens (Fig. 2)', '#FEF3C7', '#92400E', [
                    ('• (a) Owner Dashboard: schedules, listings', False),
                    ('• (b) Renter Dashboard: search, booking', False),
                    ('• (c) Passenger Confirmed Ride: agreed fare', False),
                    ('• (d) Booking Chat: credential privacy alert', False),
                    ('• (e) Realtime Tracker: map & 10km geofence', False)
                ]),
                ('4.3 Security Implementation', '#FEF3C7', '#92400E', [
                    ('• Driving License Verification', True),
                    ('  Mandatory legal vetting before rental', False),
                    ('• Pre/Post Condition Media', True),
                    ('  Eliminates disputes over damage', False),
                    ('• Web Audio API Alarm', True),
                    ('  Audible breach alarm on geofence breach', False)
                ])
            ]
        },
        {
            'title': 'Phase 5: Empirical Evaluation', 'x': 1345, 'w': 275,
            'fill': '#FAF5FF', 'stroke': '#DDD6FE', 'hdr_fill': '#7C3AED',
            'cards': [
                ('5.1 Qualitative Study', '#EDE9FE', '#5B21B6', [
                    ('• Formative Interviews (P1-P4)', True),
                    ('  In-depth contextual inquiries with', False),
                    ('  owners, renters, and passengers', False),
                    ('• Thematic Analysis', True),
                    ('  Empirical tension & behavioral validation', False)
                ]),
                ('5.2 Empirical Findings', '#EDE9FE', '#5B21B6', [
                    ('• P1, P4 (Owners):', True),
                    ('  Live GPS, license & deposit mandatory', False),
                    ('• P2 (Renter):', True),
                    ('  Rickshaw fatigue; SKOOT failure;', False),
                    ('  trip-chaining seen as "great deal"', False),
                    ('• P3 (Passenger):', True),
                    ('  Refusal to carry others ("safety first")', False)
                ]),
                ('5.3 Tri-Pillar Impact [8]', '#EDE9FE', '#5B21B6', [
                    ('• Economic: Decent peer work (SDG 8.3)', True),
                    ('• Social: Inclusive local transit (SDG 10, 11)', True),
                    ('• Environmental: Asset efficiency without', True),
                    ('  new manufacturing (SDG 12.2)', False)
                ])
            ]
        }
    ]

    for p in phases:
        x, w = p['x'], p['w']
        draw.rounded_rectangle([x, 95, x+w, 830], radius=8, fill=p['fill'], outline=p['stroke'], width=2)
        draw.rounded_rectangle([x+10, 105, x+w-10, 143], radius=6, fill=p['hdr_fill'])
        draw.text((x + w/2, 124), p['title'], font=hdr_font, fill='#FFFFFF', anchor='mm')

        # Draw cards
        curr_y = 153
        num_cards = len(p['cards'])
        for cidx, (ctitle, ctag_fill, ctag_text, clines) in enumerate(p['cards']):
            card_h = 158 if num_cards == 4 else (205 if cidx != 1 else 225)
            if p['title'].startswith('Phase 3') and cidx == 3:
                card_h = 188
            elif p['title'].startswith('Phase 3'):
                card_h = 138

            # Card background
            card_outline = '#10B981' if (p['title'].startswith('Phase 3') and cidx == 3) else '#CBD5E1'
            card_width = 2 if (p['title'].startswith('Phase 3') and cidx == 3) else 1
            draw.rounded_rectangle([x+10, curr_y, x+w-10, curr_y+card_h], radius=6, fill='#FFFFFF', outline=card_outline, width=card_width)

            # Tag badge
            tag_w = min(len(ctitle) * 7 + 16, w - 36)
            draw.rounded_rectangle([x+18, curr_y+8, x+18+tag_w, curr_y+30], radius=4, fill=ctag_fill)
            draw.text((x+26, curr_y+19), ctitle, font=tag_font, fill=ctag_text, anchor='lm')

            # Text lines
            line_y = curr_y + 42
            for line, is_bold in clines:
                f = bold_font if is_bold else body_font
                c = '#0F172A' if is_bold else '#475569'
                if p['title'].startswith('Phase 3') and 'Outcome' in line:
                    f = bold_font
                    c = '#047857'
                draw.text((x+18, line_y), line, font=f, fill=c)
                line_y += 17

            curr_y += card_h + 10

    # Draw arrows between phases
    arrow_points = [(325, 462, 355, 462),
                    (650, 462, 680, 462),
                    (1000, 462, 1030, 462),
                    (1315, 462, 1345, 462)]
    for x1, y1, x2, y2 in arrow_points:
        draw.line([x1, y1, x2-6, y2], fill='#2563EB', width=3)
        draw.polygon([(x2, y2), (x2-8, y2-5), (x2-8, y2+5)], fill='#2563EB')

    # Draw feedback loop at bottom
    draw.line([1482, 830, 1482, 870], fill='#4F46E5', width=2)
    draw.line([1482, 870, 840, 870], fill='#4F46E5', width=2)
    draw.line([840, 870, 840, 836], fill='#4F46E5', width=2)
    draw.polygon([(840, 830), (835, 838), (845, 838)], fill='#4F46E5')

    draw.rounded_rectangle([980, 858, 1340, 882], radius=4, fill='#FFFFFF', outline='#C7D2FE', width=1)
    draw.text((1160, 870), "Empirical qualitative feedback informing iterative mechanism refinement", font=small_font, fill='#4338CA', anchor='mm')

    img.save(out_path, 'PNG', optimize=True)
    print(f"Generated PNG: {out_path} ({img.size})")

if __name__ == '__main__':
    os.makedirs('figures', exist_ok=True)
    
    # 1. Draw.io XML
    drawio_content = build_drawio_xml()
    with open('figures/figure1_methodology_workflow.drawio', 'w', encoding='utf-8') as f:
        f.write(drawio_content)
    print("Wrote figures/figure1_methodology_workflow.drawio")

    # 2. SVG
    svg_content = build_svg()
    with open('figures/figure1_methodology_workflow.svg', 'w', encoding='utf-8') as f:
        f.write(svg_content)
    print("Wrote figures/figure1_methodology_workflow.svg")

    # 3. PNG
    build_png_from_layout('figures/figure1_methodology_workflow.png')
