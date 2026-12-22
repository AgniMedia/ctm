from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
GREY = RGBColor(0x6B, 0x6B, 0x6B)
d = Document()
for s in d.sections:
    s.top_margin = s.bottom_margin = Inches(0.7); s.left_margin = s.right_margin = Inches(0.8)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10.5)
d.core_properties.title = "Financial controller resume template"
d.core_properties.author = "Controller Today"

def para(text="", bold=False, size=None, grey=False, align=None, space_after=4, italic=False):
    p = d.add_paragraph(); p.paragraph_format.space_after = Pt(space_after); p.paragraph_format.space_before = Pt(0)
    if align: p.alignment = align
    r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if grey: r.font.color.rgb = GREY
    return p

def heading(text):
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text.upper()); r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)

def bullet(text, grey=True):
    p = d.add_paragraph(style="List Bullet"); p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    if grey: r.font.color.rgb = GREY

para("How to use this template: replace every grey line and every [bracket] with your own facts, then delete this note. Grey text is sample wording, not a real person. Keep the plain layout: applicant tracking systems read standard headings and single columns most reliably.", italic=True, size=9, space_after=10)
para("[YOUR NAME], CPA", bold=True, size=18, space_after=2)
para("Financial Controller", size=12, space_after=2)
para("[City, State]  |  [Phone]  |  [Email]  |  [LinkedIn URL]", size=10, space_after=6)

heading("Summary")
para("Financial controller with [12] years in [manufacturing and distribution], most recently at a [$400M] private company with [five] entities. Run a [6]-day close, [two] clean audits and a move from [QuickBooks] to [NetSuite]. [CPA.]", grey=True)

heading("Core skills")
para("Month-end close and consolidation  |  US GAAP (ASC 606, ASC 842)  |  External audit and PBC management  |  SOX and internal controls  |  [NetSuite / SAP / Oracle]  |  [FloQast / BlackLine]  |  Team leadership", grey=True)

heading("Experience")
para("Controller  |  [Company], [City, State]  |  [2022] to present", bold=True, space_after=1)
para("[One line on the company: revenue, entities, industry, public or private.]", grey=True, italic=True, space_after=2)
for b in ["Own the close, consolidation and financial statements for [five] US entities ([$400M] revenue)",
          "Cut the monthly close from [11] to [6] business days in [18] months by moving reconciliations to a daily cycle",
          "Led the [NetSuite] implementation; cutover on schedule with no restatement of opening balances",
          "Delivered [two] clean audits with [no] material audit adjustments, down from [four] proposed the year before",
          "Built a team of [6]; promoted [2] staff accountants to senior"]:
    bullet(b)
para("", space_after=4)
para("Assistant Controller  |  [Company], [City, State]  |  [2018] to [2022]", bold=True, space_after=1)
for b in ["Ran the year-end audit and PBC list; proposed adjustments fell from [five] to [one]",
          "Implemented ASC 606 for [multi-element] contracts across [three] revenue streams",
          "Designed account reconciliation thresholds that cut review time by [30%]"]:
    bullet(b)
para("", space_after=4)
para("[Earlier role]  |  [Company], [City, State]  |  [Years]", bold=True, space_after=1)
bullet("[One or two lines with your most relevant result]")

heading("Systems")
para("ERP: [NetSuite, SAP]  |  Close and reconciliation: [FloQast]  |  Reporting: [Excel, Power BI]", grey=True)

heading("Certifications")
para("Certified Public Accountant (CPA), [State], [Year]", grey=True)

heading("Education")
para("[BS, Accounting], [University], [Year]", grey=True)

d.save("/mnt/project-files/controller-today/site/assets/templates/financial-controller-resume-template.docx")
print("saved")
