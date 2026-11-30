import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def parse_md_paper(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split into lines
    lines = content.split('\n')
    title = lines[0].replace('# ', '').strip()

    sections = {}
    current_sec = None
    sec_content = []

    for line in lines[1:]:
        if line.startswith('## '):
            if current_sec:
                sections[current_sec] = '\n'.join(sec_content).strip()
            current_sec = line.replace('## ', '').strip()
            sec_content = []
        else:
            sec_content.append(line)
    if current_sec:
        sections[current_sec] = '\n'.join(sec_content).strip()

    return title, sections

def count_words(text):
    clean_lines = []
    for line in text.strip().split('\n'):
        l = line.strip()
        # Ignore image markdown lines
        if l.startswith('![') and '](' in l:
            continue
        if l.startswith('|') and l.endswith('|'):
            cells = [c.strip() for c in l.split('|') if c.strip() and not set(c.strip()).issubset({'-', ':', '|'})]
            clean_lines.append(' '.join(cells))
        elif set(l).issubset({'-', '=', '#', ' '}):
            continue
        else:
            # Strip markdown italics/bold
            l = re.sub(r'[*_`]', '', l)
            l = re.sub(r'^#+\s*', '', l)
            clean_lines.append(l)

    full_text = ' '.join(clean_lines)
    tokens = [w for w in full_text.split() if w]
    return len(tokens), tokens

def verify_paper(title, sections):
    print("=" * 60)
    print("ACADEMIC RIGOUR & INTEGRITY VERIFICATION AUDIT")
    print("=" * 60)

    # 1. Section Headings Check
    expected_headings = [
        "Objective and Significance",
        "Methodology/Approach",
        "Results/Findings",
        "Contributions and Implications"
    ]
    for eh in expected_headings:
        assert eh in sections, f"Missing required heading: {eh}"
        print(f"Heading verified: '{eh}'")

    # 2. Forbidden Phrases Check
    full_corpus = title + "\n" + "\n".join([f"## {k}\n{v}" for k, v in sections.items()])
    assert 'campus mobility' not in full_corpus.lower(), "Found forbidden phrase 'campus mobility'!"
    assert 'no gps' not in full_corpus.lower(), "Found contradictory phrase 'no GPS'!"
    print("Forbidden phrases audit passed: Zero instances of 'campus mobility' or 'no GPS'.")

    # 3. Citation Sequence Verification
    # Find all citation callouts [X] or [X, Y]
    calls = re.findall(r'\[(\d+(?:,\s*\d+)*)\]', full_corpus)
    first_seen = {}
    idx = 0
    for c in calls:
        nums = [int(n.strip()) for n in c.split(',')]
        for n in nums:
            if n not in first_seen:
                first_seen[n] = idx
                idx += 1

    sorted_citations = sorted(first_seen.items(), key=lambda x: x[1])
    cit_order = [k for k, v in sorted_citations]
    print(f"Citation order of first appearance: {cit_order}")
    assert cit_order == [1, 2, 3, 4, 5, 6, 7, 8], f"Citations not strictly sequential! Found: {cit_order}"
    print("Citation order audit passed: Strictly sequential [1] -> [8].")

    # 4. Word Count Breakdown
    print("-" * 60)
    print("WORD COUNT BREAKDOWN (ALL COMPONENTS)")
    print("-" * 60)
    title_count, _ = count_words(title)
    print(f"{'Title':35}: {title_count:3} words")

    total_words = title_count
    for sec_name in ["Objective and Significance", "Methodology/Approach", "Results/Findings", "Contributions and Implications", "References"]:
        text = f"## {sec_name}\n" + sections[sec_name]
        cnt, _ = count_words(text)
        total_words += cnt
        print(f"{sec_name:35}: {cnt:3} words")

    print("=" * 60)
    print(f"{'TOTAL ENTIRE SUBMISSION':35}: {total_words:3} words")
    print(f"{'TARGET CEILING (Semantic)':35}: 760 words")
    print(f"{'CEILING (HCI International 2027)':35}: 800 words")
    print(f"{'HEADROOM / BUFFER (vs 800)':35}: {800 - total_words:3} words")
    assert total_words < 760, f"TOTAL EXCEEDS 760 SEMANTIC TARGET: {total_words}"
    assert total_words < 800, f"TOTAL EXCEEDS 800 WORDS: {total_words}"
    raw_words = len(full_corpus.split())
    print(f"{'RAW MARKDOWN WHITESPACE COUNT':35}: {raw_words:3} words")
    assert raw_words < 800, f"RAW MARKDOWN EXCEEDS 800 WORDS: {raw_words}"
    print("WORD COUNT AUDIT PASSED: STRICTLY UNDER 760 SEMANTIC & 800 RAW/HCII!")
    print("=" * 60)
    return total_words

def generate_docx(title, sections, out_docx_path):
    doc = Document()

    # Set 1-inch margins
    for s in doc.sections:
        s.top_margin = Inches(1)
        s.bottom_margin = Inches(1)
        s.left_margin = Inches(1)
        s.right_margin = Inches(1)

    # Document Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title_run = p_title.add_run(title)
    p_title_run.font.name = 'Times New Roman'
    p_title_run.font.size = Pt(14)
    p_title_run.font.bold = True
    p_title_run.font.color.rgb = RGBColor(15, 23, 42)

    # Target track note
    p_track = doc.add_paragraph()
    p_track.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_track_run = p_track.add_run("Submission Track: Sustainability, SDGs and HCI | HCI International 2027")
    p_track_run.font.name = 'Times New Roman'
    p_track_run.font.size = Pt(10)
    p_track_run.font.italic = True
    p_track_run.font.color.rgb = RGBColor(100, 116, 139)

    # Function to add heading
    def add_sec_heading(name):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        run = h.add_run(name)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = RGBColor(15, 23, 42)

    def add_body_paragraph(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10.5)
        run.font.color.rgb = RGBColor(30, 41, 59)
        return p

    # 1. Objective and Significance
    add_sec_heading("Objective and Significance")
    add_body_paragraph(sections["Objective and Significance"])

    # 2. Methodology/Approach
    add_sec_heading("Methodology/Approach")
    # Separate text from table and figure
    m_lines = sections["Methodology/Approach"].split('\n')
    m_body = []
    in_table = False
    table_caption = "Table 1. Design mechanisms and SDG targets."
    table_rows = []
    fig1_caption = ""

    for l in m_lines:
        if l.startswith('Table 1.'):
            in_table = True
            table_caption = l.strip()
        elif in_table and l.startswith('|'):
            if not set(l.replace('|', '').strip()).issubset({'-', ':', ' '}):
                cells = [c.strip() for c in l.split('|')[1:-1]]
                table_rows.append(cells)
        elif l.startswith('*Fig. 1.') or l.startswith('Fig. 1.'):
            in_table = False
            fig1_caption = l.replace('*', '').strip()
        elif not in_table and not l.startswith('!['):
            m_body.append(l)

    add_body_paragraph('\n'.join(m_body).strip())

    # Add Table 1 in docx
    p_tab_cap = doc.add_paragraph()
    p_tab_cap.paragraph_format.space_before = Pt(6)
    p_tab_cap.paragraph_format.space_after = Pt(2)
    tcap_run = p_tab_cap.add_run(table_caption)
    tcap_run.font.name = 'Times New Roman'
    tcap_run.font.size = Pt(9.5)
    tcap_run.font.bold = True

    if table_rows:
        table = doc.add_table(rows=len(table_rows), cols=len(table_rows[0]))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        for r_idx, row in enumerate(table_rows):
            for c_idx, cell_text in enumerate(row):
                cell = table.cell(r_idx, c_idx)
                cell.text = cell_text
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(8.5)
                    if r_idx == 0:
                        run.font.bold = True
                # Add shading to header
                if r_idx == 0:
                    shading = parse_xml(r'<w:shd {} w:fill="E2E8F0"/>'.format(nsdecls('w')))
                    cell._tc.get_or_add_tcPr().append(shading)

    # Embed Figure 1
    if os.path.exists('figures/figure1_methodology_workflow.png'):
        doc.add_paragraph().paragraph_format.space_before = Pt(6)
        doc.add_picture('figures/figure1_methodology_workflow.png', width=Inches(6.5))
        p_f1 = doc.add_paragraph()
        p_f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f1.paragraph_format.space_after = Pt(6)
        r_f1 = p_f1.add_run(fig1_caption if fig1_caption else "Fig. 1. Methodological workflow.")
        r_f1.font.name = 'Times New Roman'
        r_f1.font.size = Pt(9)
        r_f1.font.italic = True

    # 3. Results/Findings
    add_sec_heading("Results/Findings")
    r_lines = sections["Results/Findings"].split('\n')
    r_body = []
    fig2_caption = ""
    for l in r_lines:
        if l.startswith('*Fig. 2.') or l.startswith('Fig. 2.'):
            fig2_caption = l.replace('*', '').strip()
        elif not l.startswith('!['):
            r_body.append(l)
    add_body_paragraph('\n'.join(r_body).strip())

    # Embed Figure 2
    if os.path.exists('figures/figure2_prototype_screens.png'):
        doc.add_paragraph().paragraph_format.space_before = Pt(6)
        doc.add_picture('figures/figure2_prototype_screens.png', width=Inches(6.5))
        p_f2 = doc.add_paragraph()
        p_f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f2.paragraph_format.space_after = Pt(6)
        r_f2 = p_f2.add_run(fig2_caption if fig2_caption else "Fig. 2. OurRide prototype screens.")
        r_f2.font.name = 'Times New Roman'
        r_f2.font.size = Pt(9)
        r_f2.font.italic = True

    # 4. Contributions and Implications
    add_sec_heading("Contributions and Implications")
    add_body_paragraph(sections["Contributions and Implications"])

    # 5. References
    add_sec_heading("References")
    ref_lines = [l.strip() for l in sections["References"].split('\n') if l.strip()]
    for ref in ref_lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.1
        run = p.add_run(ref)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(51, 65, 85)

    doc.save(out_docx_path)
    print(f"Generated DOCX submission: {out_docx_path}")

if __name__ == '__main__':
    md_path = 'paper/OurRide_HCII2027_Abstract.md'
    docx_path = 'paper/Our_Ride_Hcii_Abstract_Revised.docx'

    title, sections = parse_md_paper(md_path)
    verify_paper(title, sections)
    generate_docx(title, sections, docx_path)
