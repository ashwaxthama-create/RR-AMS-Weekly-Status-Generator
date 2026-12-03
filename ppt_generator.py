from io import BytesIO
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

NAVY = RGBColor(23,54,93)
BLUE = RGBColor(31,78,121)
GREY = RGBColor(90,98,105)

def add_text(slide, text, x, y, w, h, size=16, bold=False, color=NAVY):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = str(text)
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    return box

def generate_report(template_file, a, cut_off):
    prs = Presentation(template_file)
    # Add a generated analytics appendix while preserving the uploaded template slides.
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_text(slide, "AMS | Analytics Snapshot", 0.55, 0.35, 12.0, 0.55, 26, True)
    add_text(slide, f"Reporting cut-off: {cut_off:%d %b %Y}", 0.58, 0.95, 8, 0.3, 11, False, GREY)
    metrics = [
        ("Total tickets", a["total"]), ("Closed", a["closed"]),
        ("Open", a["open"]), ("Overdue", a["overdue"]),
        ("Resolved", f'{a["resolved_pct"]}%'),
        ("Median turnaround", f'{a["median_turnaround"]:.1f} days' if a["median_turnaround"] is not None else "N/A")
    ]
    for i,(label,value) in enumerate(metrics):
        col=i%3; row=i//3
        x=0.65+col*4.1; y=1.65+row*1.25
        add_text(slide, label.upper(), x, y, 3.6, 0.28, 10, True, GREY)
        add_text(slide, value, x, y+0.28, 3.6, 0.55, 24, True, BLUE)
    add_text(slide, "Module performance", 0.65, 4.45, 5, 0.4, 18, True)
    rows = a["module_summary"].to_dict("records")
    table = slide.shapes.add_table(len(rows)+1, 5, Inches(0.65), Inches(4.95), Inches(12.0), Inches(0.36*(len(rows)+1))).table
    headers=["Module","Total","Closed","Open","Overdue"]
    for j,h in enumerate(headers):
        cell=table.cell(0,j); cell.text=h
        for p in cell.text_frame.paragraphs:
            p.font.bold=True; p.font.color.rgb=RGBColor(255,255,255); p.font.size=Pt(10)
        cell.fill.solid(); cell.fill.fore_color.rgb=BLUE
    for i,row in enumerate(rows,1):
        vals=[row["Module"],row["Total"],row["Closed"],row["Open"],row["Overdue"]]
        for j,v in enumerate(vals):
            table.cell(i,j).text=str(v)
            for p in table.cell(i,j).text_frame.paragraphs:
                p.font.size=Pt(10)
    out=BytesIO(); prs.save(out); out.seek(0)
    return out.getvalue()
