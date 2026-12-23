"""Make the Controller Today Excel templates. Sample data is marked; inputs are blue; formulas black."""
import datetime, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site", "assets", "templates")
F = "Arial"
H = Font(name=F, bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F2A36")
INP = Font(name=F, color="0000FF"); NORM = Font(name=F); BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14); NOTE = Font(name=F, italic=True, color="555555", size=9)
YEL = PatternFill("solid", fgColor="FFF59D"); SAMPLE = PatternFill("solid", fgColor="F1F4F7")
thin = Side(style="thin", color="C9CFD6"); BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
D = "mmm d, yyyy"; M = '#,##0.00;(#,##0.00);"-"'


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        x = ws.cell(row=row, column=i, value=c); x.font = H; x.fill = HF; x.alignment = Alignment(wrap_text=True, vertical="center")
    if widths:
        for i, w in enumerate(widths, 1): ws.column_dimensions[get_column_letter(i)].width = w


def readme(wb, title, lines):
    ws = wb.create_sheet("How to use", 0)
    ws.column_dimensions["A"].width = 110
    ws["A1"] = title; ws["A1"].font = TITLE
    r = 3
    for l in lines:
        ws.cell(row=r, column=1, value=l).font = BOLD if l.endswith(":") else NORM
        ws.cell(row=r, column=1).alignment = Alignment(wrap_text=True)
        r += 1
    r += 1
    ws.cell(row=r, column=1, value="Key: blue text = values you type. Yellow cells = settings to change first. Black text = formulas; don't overwrite them. Grey rows = sample data to replace.").font = NOTE
    ws.cell(row=r + 1, column=1, value="Made by Controller Today (preview edition, December 2026). Free to use and change. No warranty: check the results before you rely on them.").font = NOTE
    return ws


def style_rows(ws, r1, r2, c1, c2, inputs, money=(), dates=(), sample=True):
    for r in range(r1, r2 + 1):
        for c in range(c1, c2 + 1):
            x = ws.cell(row=r, column=c); x.border = BOX
            x.font = INP if c in inputs else NORM
            if sample: x.fill = SAMPLE
            if c in money: x.number_format = M
            if c in dates: x.number_format = D


# 1. Month-end close checklist
def close_checklist():
    wb = Workbook(); ws = wb.active; ws.title = "Checklist"
    ws["A1"] = "Month-end close checklist"; ws["A1"].font = TITLE
    ws["A2"] = "Period end date"; ws["A2"].font = BOLD
    ws["C2"] = datetime.date(2026, 12, 31); ws["C2"].font = INP; ws["C2"].fill = YEL; ws["C2"].number_format = D
    ws["A3"] = "Holidays (list on the Holidays sheet) are skipped when due dates are counted."; ws["A3"].font = NOTE
    cols = ["#", "Area", "Task", "Owner", "Reviewer", "Due (business day)", "Due date", "Status", "Done on", "Days late", "Notes"]
    header(ws, 5, cols, [5, 16, 46, 14, 14, 12, 14, 13, 14, 10, 30])
    tasks = [
        ("Cut-off", "Confirm shipping and receiving cut-off; lock prior period for non-close users", "AP lead", "Controller", 1),
        ("Cash", "Download bank statements and reconcile all bank accounts", "Staff accountant", "Assistant controller", 1),
        ("AP", "Close AP subledger; review goods received not invoiced", "AP lead", "Assistant controller", 1),
        ("Payroll", "Book payroll accrual for unpaid days and employer taxes", "Senior accountant", "Assistant controller", 2),
        ("Accruals", "Book recurring accruals: utilities, freight, professional fees", "Senior accountant", "Assistant controller", 2),
        ("Prepaids", "Amortize prepaid expenses from the schedule", "Staff accountant", "Senior accountant", 2),
        ("Fixed assets", "Record additions, disposals and depreciation", "Staff accountant", "Senior accountant", 2),
        ("Leases", "Post monthly lease entries from the ASC 842 schedule", "Senior accountant", "Assistant controller", 2),
        ("Revenue", "Review billing cut-off, deferred revenue and unbilled receivables", "Revenue accountant", "Controller", 3),
        ("AR", "Close AR subledger; update allowance for credit losses", "AR lead", "Assistant controller", 3),
        ("Inventory", "Post inventory adjustments and reserve review", "Cost accountant", "Controller", 3),
        ("Intercompany", "Match and eliminate intercompany balances", "Senior accountant", "Assistant controller", 3),
        ("Reconciliations", "Complete balance sheet reconciliations with sign-off", "Team", "Assistant controller", 4),
        ("Review", "Flux analysis of P&L and balance sheet; explain changes over threshold", "Assistant controller", "Controller", 4),
        ("Tax", "Book income tax provision estimate", "Tax lead", "Controller", 4),
        ("Reporting", "Prepare financial statements and management package", "Assistant controller", "Controller", 5),
        ("Sign-off", "Controller review and sign-off; send package to CFO", "Controller", "CFO", 6),
    ]
    status = ["Done", "Done", "Done", "Done", "Done", "Done", "In progress", "Not started", "Not started", "In progress", "Not started", "Not started", "Not started", "Not started", "Not started", "Not started", "Not started"]
    done = [datetime.date(2027, 1, 4), datetime.date(2027, 1, 5), datetime.date(2027, 1, 4), datetime.date(2027, 1, 5), datetime.date(2027, 1, 6), datetime.date(2027, 1, 5)]
    r0 = 6; n = 40
    for i in range(n):
        r = r0 + i
        ws.cell(row=r, column=1, value=i + 1)
        if i < len(tasks):
            a, t, o, rv, d = tasks[i]
            for c, v in zip(range(2, 7), (a, t, o, rv, d)): ws.cell(row=r, column=c, value=v)
            ws.cell(row=r, column=8, value=status[i])
            if i < len(done): ws.cell(row=r, column=9, value=done[i])
        ws.cell(row=r, column=7, value=f'=IF(F{r}="","",WORKDAY($C$2,F{r},Holidays!$A$2:$A$30))')
        ws.cell(row=r, column=10, value=f'=IF(OR(G{r}="",H{r}="Not applicable"),"",IF(I{r}<>"",MAX(0,NETWORKDAYS(G{r},I{r},Holidays!$A$2:$A$30)-1),""))')
    style_rows(ws, r0, r0 + len(tasks) - 1, 1, 11, inputs={2, 3, 4, 5, 6, 8, 9, 11}, dates={7, 9})
    style_rows(ws, r0 + len(tasks), r0 + n - 1, 1, 11, inputs={2, 3, 4, 5, 6, 8, 9, 11}, dates={7, 9}, sample=False)
    dv = DataValidation(type="list", formula1='"Not started,In progress,Done,Not applicable"', allow_blank=True)
    ws.add_data_validation(dv); dv.add(f"H{r0}:H{r0 + n - 1}")
    ws.conditional_formatting.add(f"A{r0}:K{r0 + n - 1}", FormulaRule(formula=[f'$H{r0}="Done"'], fill=PatternFill("solid", fgColor="DCEFE1")))
    last = r0 + n - 1
    s = wb.create_sheet("Summary")
    s["A1"] = "Close status"; s["A1"].font = TITLE; s.column_dimensions["A"].width = 34; s.column_dimensions["B"].width = 14
    rows = [("Tasks listed", f'=COUNTA(Checklist!C{r0}:C{last})', "0"),
            ("Done", f'=COUNTIF(Checklist!H{r0}:H{last},"Done")', "0"),
            ("In progress", f'=COUNTIF(Checklist!H{r0}:H{last},"In progress")', "0"),
            ("Not started", f'=COUNTIF(Checklist!H{r0}:H{last},"Not started")', "0"),
            ("Not applicable", f'=COUNTIF(Checklist!H{r0}:H{last},"Not applicable")', "0"),
            ("Percent complete (excluding not applicable)", "=IF(B3-B7=0,0,B4/(B3-B7))", "0%"),
            ("Tasks finished late", f'=COUNTIF(Checklist!J{r0}:J{last},">0")', "0"),
            ("Open tasks past their due date", f'=SUMPRODUCT((Checklist!H{r0}:H{last}<>"Done")*(Checklist!H{r0}:H{last}<>"Not applicable")*(Checklist!G{r0}:G{last}<>"")*(Checklist!G{r0}:G{last}<B11))', "0"),
            ("Report date (change to today)", datetime.date(2027, 1, 6), D),
            ("Close finishes on (last due date)", f'=MAX(Checklist!G{r0}:G{last})', D)]
    for i, (k, v, fmt) in enumerate(rows, 3):
        s.cell(row=i, column=1, value=k).font = NORM
        c = s.cell(row=i, column=2, value=v); c.number_format = fmt; c.font = INP if not str(v).startswith("=") else NORM
        if k.startswith("Report date"): c.fill = YEL
    h = wb.create_sheet("Holidays")
    h["A1"] = "Holiday dates (one per row)"; h["A1"].font = BOLD; h.column_dimensions["A"].width = 28
    hol = [datetime.date(2027, 1, 1), datetime.date(2027, 1, 18), datetime.date(2027, 2, 15), datetime.date(2027, 5, 31), datetime.date(2027, 7, 5),
           datetime.date(2027, 9, 6), datetime.date(2027, 11, 25), datetime.date(2027, 12, 24)]
    for i, d in enumerate(hol, 2):
        c = h.cell(row=i, column=1, value=d); c.number_format = D; c.font = INP; c.fill = SAMPLE
    h["C2"] = "Sample: US holidays many companies observe in 2027. Replace with your own company calendar."; h["C2"].font = NOTE
    readme(wb, "Month-end close checklist", [
        "What it does:", "Lists close tasks with owners, reviewers and a due business day, works out each due date from your period end date, and summarizes progress.",
        "Steps:",
        "1. On Checklist, set the period end date in the yellow cell C2.",
        "2. On Holidays, replace the sample dates with your company's holidays.",
        "3. Replace the grey sample tasks with your own. Due (business day) is the number of business days after period end, so 1 is the first business day.",
        "4. Update Status as work finishes, and type the date in Done on. Days late fills in when a task is done after its due date.",
        "5. On Summary, change the report date to today to see open tasks past their due date.",
        "Formulas used: WORKDAY, NETWORKDAYS, COUNTIF, SUMPRODUCT. They work in Excel, Google Sheets and LibreOffice.",
        "Related guide: controllertoday.com/month-end-close-checklist.html"])
    p = os.path.join(OUT, "month-end-close-checklist.xlsx"); wb.save(p); return p


# 2. Balance sheet reconciliation
def bs_recon():
    wb = Workbook(); ws = wb.active; ws.title = "Reconciliation"
    ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 16; ws.column_dimensions["C"].width = 14; ws.column_dimensions["D"].width = 12; ws.column_dimensions["E"].width = 30
    ws["A1"] = "Balance sheet account reconciliation"; ws["A1"].font = TITLE
    info = [("Account number and name", "1200 Accounts receivable, trade"), ("Period end date", datetime.date(2026, 12, 31)), ("Materiality threshold for differences", 500),
            ("Prepared by", "Staff accountant"), ("Prepared on", datetime.date(2027, 1, 5)), ("Reviewed by", "Assistant controller"), ("Reviewed on", datetime.date(2027, 1, 7))]
    for i, (k, v) in enumerate(info, 3):
        ws.cell(row=i, column=1, value=k).font = BOLD
        c = ws.cell(row=i, column=2, value=v); c.font = INP; c.fill = YEL if i in (4, 5) else SAMPLE
        if isinstance(v, datetime.date): c.number_format = D
        if isinstance(v, int): c.number_format = M
    ws["A11"] = "1. Balance per general ledger"; ws["A11"].font = BOLD
    ws["B11"] = 1284630.15; ws["B11"].font = INP; ws["B11"].fill = SAMPLE; ws["B11"].number_format = M
    ws["A13"] = "2. Balance per supporting document"; ws["A13"].font = BOLD
    header(ws, 14, ["Source", "Amount", "Document date", "", "Reference"])
    sup = [("AR aging report total", 1291480.15, datetime.date(2026, 12, 31), "Aging run Jan 2, 2027")]
    for i in range(5):
        r = 15 + i
        if i < len(sup):
            for c, v in zip((1, 2, 3, 5), sup[i]): ws.cell(row=r, column=c, value=v)
    style_rows(ws, 15, 15, 1, 5, inputs={1, 2, 3, 5}, money={2}, dates={3})
    style_rows(ws, 16, 19, 1, 5, inputs={1, 2, 3, 5}, money={2}, dates={3}, sample=False)
    ws["A20"] = "Total supporting balance"; ws["A20"].font = BOLD; ws["B20"] = "=SUM(B15:B19)"; ws["B20"].number_format = M; ws["B20"].font = BOLD
    ws["A22"] = "3. Reconciling items (positive if the GL is higher than support)"; ws["A22"].font = BOLD
    header(ws, 23, ["Description", "Amount", "Date arose", "Age (days)", "Action and owner"])
    items = [("Cash received Dec 31 posted to GL, not yet applied in AR subledger", -6250.00, datetime.date(2026, 12, 31), "Apply in subledger, AR lead"),
             ("Credit memo CM-2291 posted to GL Dec 29, applied in AR subledger Jan 2", -600.00, datetime.date(2026, 12, 29), "Timing only, clears in January")]
    for i in range(10):
        r = 24 + i
        if i < len(items):
            d, a, dt, act = items[i]
            ws.cell(row=r, column=1, value=d); ws.cell(row=r, column=2, value=a); ws.cell(row=r, column=3, value=dt); ws.cell(row=r, column=5, value=act)
        ws.cell(row=r, column=4, value=f'=IF(C{r}="","",$B$4-C{r})')
    style_rows(ws, 24, 25, 1, 5, inputs={1, 2, 3, 5}, money={2}, dates={3})
    style_rows(ws, 26, 33, 1, 5, inputs={1, 2, 3, 5}, money={2}, dates={3}, sample=False)
    ws["A34"] = "Total reconciling items"; ws["A34"].font = BOLD; ws["B34"] = "=SUM(B24:B33)"; ws["B34"].number_format = M; ws["B34"].font = BOLD
    ws["A36"] = "Unexplained difference (GL less support less reconciling items)"; ws["A36"].font = BOLD
    ws["B36"] = "=ROUND(B11-B20-B34,2)"; ws["B36"].number_format = M; ws["B36"].font = BOLD
    ws["A37"] = "Status"; ws["A37"].font = BOLD
    ws["B37"] = '=IF(ABS(B36)<=B5,IF(ABS(B36)<0.005,"Reconciled","Reconciled within threshold"),"Not reconciled: investigate")'; ws["B37"].font = BOLD
    ws["A38"] = "Reconciling items older than 60 days"; ws["B38"] = '=COUNTIF(D24:D33,">60")'
    ws["A39"] = "Review complete"; ws["B39"] = '=IF(AND(B8<>"",B9<>"",B9>=B7),"Yes","No")'
    ws.conditional_formatting.add("B37", FormulaRule(formula=['LEFT(B37,3)="Not"'], fill=PatternFill("solid", fgColor="F8D7DA")))
    # tracker
    t = wb.create_sheet("Tracker")
    t["A1"] = "Reconciliation tracker"; t["A1"].font = TITLE
    header(t, 3, ["Account", "Risk", "Frequency", "Preparer", "Reviewer", "GL balance", "Reconciled balance", "Difference", "Status"], [36, 9, 12, 18, 18, 16, 16, 14, 26])
    acc = [("1010 Operating cash", "High", "Monthly", 2845112.40, 2845112.40), ("1200 Accounts receivable, trade", "High", "Monthly", None, None),
           ("1300 Inventory", "High", "Monthly", 4120887.00, 4119240.00), ("1400 Prepaid expenses", "Low", "Quarterly", 186300.00, 186300.00),
           ("2000 Accounts payable", "High", "Monthly", 1904772.55, 1904772.55), ("2100 Accrued liabilities", "Medium", "Monthly", 642018.00, 641918.00),
           ("2300 Operating lease liability", "Medium", "Monthly", 550034.17, 550034.17)]
    for i in range(25):
        r = 4 + i
        if i < len(acc):
            a, rk, fq, gl, rec = acc[i]
            for c, v in zip(range(1, 4), (a, rk, fq)): t.cell(row=r, column=c, value=v)
            t.cell(row=r, column=4, value="Staff accountant"); t.cell(row=r, column=5, value="Assistant controller")
            if gl is None:
                t.cell(row=r, column=6, value="=Reconciliation!B11"); t.cell(row=r, column=7, value="=Reconciliation!B20+Reconciliation!B34")
            else:
                t.cell(row=r, column=6, value=gl); t.cell(row=r, column=7, value=rec)
        t.cell(row=r, column=8, value=f'=IF(F{r}="","",ROUND(F{r}-G{r},2))')
        t.cell(row=r, column=9, value=f'=IF(H{r}="","",IF(ABS(H{r})<=Reconciliation!$B$5,"Reconciled","Investigate"))')
    style_rows(t, 4, 3 + len(acc), 1, 9, inputs={1, 2, 3, 4, 5, 6, 7}, money={6, 7, 8})
    style_rows(t, 4 + len(acc), 28, 1, 9, inputs={1, 2, 3, 4, 5, 6, 7}, money={6, 7, 8}, sample=False)
    t["F5"].font = Font(name=F, color="008000"); t["G5"].font = Font(name=F, color="008000")
    t["A30"] = "Accounts to investigate"; t["A30"].font = BOLD; t["B30"] = '=COUNTIF(I4:I28,"Investigate")'
    dv = DataValidation(type="list", formula1='"High,Medium,Low"', allow_blank=True); t.add_data_validation(dv); dv.add("B4:B28")
    readme(wb, "Balance sheet reconciliation", [
        "What it does:", "Reconciles one account: the general ledger balance against supporting documents, with a list of reconciling items, their age and an automatic status. The Tracker sheet lists every account with its risk and status.",
        "Steps:",
        "1. On Reconciliation, set the period end date and your threshold for differences in the yellow cells.",
        "2. Type the GL balance, then the supporting balances (bank statement, subledger, schedule).",
        "3. List each reconciling item with its date. Positive amounts mean the GL is higher than the support.",
        "4. Status shows Reconciled when the unexplained difference is within your threshold. Items older than 60 days are counted so you can chase them.",
        "5. Copy the Reconciliation sheet once per account, or keep one file per account, and record each on Tracker.",
        "Sample data: the grey rows show an accounts receivable reconciliation and a tracker. Replace them with your own.",
        "Related guide: controllertoday.com/balance-sheet-reconciliation-process.html"])
    p = os.path.join(OUT, "balance-sheet-reconciliation.xlsx"); wb.save(p); return p


# 3. Accrual roll-forward
def accruals():
    wb = Workbook(); ws = wb.active; ws.title = "Accruals"
    ws["A1"] = "Accrual schedule and roll-forward"; ws["A1"].font = TITLE
    ws["A2"] = "Month end"; ws["A2"].font = BOLD; ws["C2"] = datetime.date(2026, 12, 31); ws["C2"].number_format = D; ws["C2"].font = INP; ws["C2"].fill = YEL
    ws["A3"] = "Flag accruals older than (days)"; ws["A3"].font = BOLD; ws["C3"] = 60; ws["C3"].font = INP; ws["C3"].fill = YEL
    cols = ["Vendor or item", "GL account", "Basis", "Month accrued", "Opening balance", "New accrual", "Reversed", "Invoices matched", "Closing balance", "Age (days)", "Flag"]
    header(ws, 5, cols, [30, 22, 34, 14, 15, 14, 14, 16, 15, 10, 16])
    rows = [("Payroll, unpaid days", "Accrued payroll", "2 days x $42,000", datetime.date(2026, 12, 31), 84000, 84000, -84000, 0),
            ("Freight, December shipments", "Accrued freight", "Shipments x average rate", datetime.date(2026, 12, 31), 38500, 41200, -38500, 0),
            ("Audit fee", "Accrued professional fees", "Engagement letter, 1/12 a month", datetime.date(2026, 12, 31), 55000, 11000, 0, 0),
            ("Consulting, Project North", "Accrued professional fees", "PO 4471, work confirmed by manager", datetime.date(2026, 9, 30), 48000, 0, 0, -30000),
            ("Utilities", "Accrued utilities", "Average of last 3 bills", datetime.date(2026, 12, 31), 9800, 10100, -9800, 0)]
    r0 = 6; n = 30
    for i in range(n):
        r = r0 + i
        if i < len(rows):
            for c, v in enumerate(rows[i], 1): ws.cell(row=r, column=c, value=v)
        ws.cell(row=r, column=9, value=f'=IF(A{r}="","",E{r}+F{r}+G{r}+H{r})')
        ws.cell(row=r, column=10, value=f'=IF(OR(D{r}="",I{r}=""),"",$C$2-D{r})')
        ws.cell(row=r, column=11, value=f'=IF(J{r}="","",IF(AND(I{r}<>0,J{r}>$C$3),"Check: aged",""))')
    style_rows(ws, r0, r0 + len(rows) - 1, 1, 11, inputs={1, 2, 3, 4, 5, 6, 7, 8}, money={5, 6, 7, 8, 9}, dates={4})
    style_rows(ws, r0 + len(rows), r0 + n - 1, 1, 11, inputs={1, 2, 3, 4, 5, 6, 7, 8}, money={5, 6, 7, 8, 9}, dates={4}, sample=False)
    last = r0 + n - 1; tr = last + 1
    ws.cell(row=tr, column=1, value="Total").font = BOLD
    for c in range(5, 10):
        L = get_column_letter(c); x = ws.cell(row=tr, column=c, value=f"=SUM({L}{r0}:{L}{last})"); x.number_format = M; x.font = BOLD
    ws.cell(row=tr + 2, column=1, value="Check: opening + new + reversed + matched = closing").font = BOLD
    x = ws.cell(row=tr + 2, column=9, value=f'=IF(ROUND(E{tr}+F{tr}+G{tr}+H{tr}-I{tr},2)=0,"OK","Difference")'); x.font = BOLD
    ws.cell(row=tr + 3, column=1, value="Closing balance per general ledger").font = BOLD
    x = ws.cell(row=tr + 3, column=9, value=219300); x.font = INP; x.fill = YEL; x.number_format = M
    ws.cell(row=tr + 4, column=1, value="Difference to general ledger").font = BOLD
    x = ws.cell(row=tr + 4, column=9, value=f"=ROUND(I{tr+3}-I{tr},2)"); x.number_format = M; x.font = BOLD
    readme(wb, "Accrual schedule and roll-forward", [
        "What it does:", "Tracks each accrual from opening balance to closing balance, ties the total to the general ledger, and flags accruals left open too long.",
        "Steps:",
        "1. Set the month end and the age limit in the yellow cells.",
        "2. For each accrual, enter the opening balance (last month's closing), this month's new accrual, reversals (negative) and invoices matched against it (negative).",
        "3. Type the GL balance for accrued liabilities. The difference to the general ledger should be zero.",
        "4. Investigate any line marked Check: aged. An accrual that is months old can mean the invoice was coded to a different account.",
        "Sample data: five grey rows show a payroll accrual, freight, an audit fee, an aged consulting accrual and utilities.",
        "Related guide: controllertoday.com/accrual-accounting.html"])
    p = os.path.join(OUT, "accrual-schedule.xlsx"); wb.save(p); return p


# 4. Financial controller monthly and quarterly review checklist
def controller_checklist():
    wb = Workbook(); ws = wb.active; ws.title = "Review checklist"
    ws["A1"] = "Financial controller review checklist"; ws["A1"].font = TITLE
    ws["A2"] = "Period"; ws["A2"].font = BOLD; ws["C2"] = "December 2026"; ws["C2"].font = INP; ws["C2"].fill = YEL
    ws["A3"] = "Quarter-end month?"; ws["A3"].font = BOLD; ws["C3"] = "Yes"; ws["C3"].font = INP; ws["C3"].fill = YEL
    dvq = DataValidation(type="list", formula1='"Yes,No"'); ws.add_data_validation(dvq); dvq.add("C3")
    cols = ["Area", "Review step", "Frequency", "Applies this period", "Evidence (file or link)", "Reviewed (Y/N)", "Date", "Comment"]
    header(ws, 5, cols, [16, 58, 12, 12, 30, 12, 14, 30])
    steps = [("Close", "Close calendar followed; late tasks explained", "Monthly"),
             ("Cash", "All bank reconciliations prepared and reviewed; no item older than 30 days", "Monthly"),
             ("Reconciliations", "High-risk balance sheet reconciliations reviewed and signed", "Monthly"),
             ("Journal entries", "Manual entries above threshold reviewed by someone other than preparer", "Monthly"),
             ("Accruals", "Accrual roll-forward ties to GL; aged accruals cleared", "Monthly"),
             ("Revenue", "Cut-off tested; deferred revenue roll-forward reviewed", "Monthly"),
             ("Analytics", "Flux analysis complete; explanations make sense", "Monthly"),
             ("Statements", "Financial statements and management package reviewed", "Monthly"),
             ("Reserves", "Allowance for credit losses, inventory and warranty reserves reviewed", "Quarterly"),
             ("Debt", "Covenant calculations prepared and checked against the credit agreement", "Quarterly"),
             ("Access", "User access to ERP and bank portals reviewed", "Quarterly"),
             ("Leases", "New and modified leases added to the ASC 842 schedule", "Quarterly"),
             ("Tax", "Estimated tax payments made and recorded by jurisdiction", "Quarterly"),
             ("Policy", "New accounting standards checked for effect and effective date", "Quarterly")]
    reviewed = ["Y"] * 8 + ["Y", "N", "", "", "", ""]
    r0 = 6; n = 30
    for i in range(n):
        r = r0 + i
        if i < len(steps):
            for c, v in enumerate(steps[i], 1): ws.cell(row=r, column=c, value=v)
            ws.cell(row=r, column=6, value=reviewed[i])
            if reviewed[i] == "Y": ws.cell(row=r, column=7, value=datetime.date(2027, 1, 8))
        ws.cell(row=r, column=4, value=f'=IF(C{r}="","",IF(OR(C{r}="Monthly",AND(C{r}="Quarterly",$C$3="Yes")),"Yes","No"))')
    style_rows(ws, r0, r0 + len(steps) - 1, 1, 8, inputs={1, 2, 3, 5, 6, 7, 8}, dates={7})
    style_rows(ws, r0 + len(steps), r0 + n - 1, 1, 8, inputs={1, 2, 3, 5, 6, 7, 8}, dates={7}, sample=False)
    dv = DataValidation(type="list", formula1='"Y,N"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"F{r0}:F{r0+n-1}")
    dvf = DataValidation(type="list", formula1='"Monthly,Quarterly"', allow_blank=True); ws.add_data_validation(dvf); dvf.add(f"C{r0}:C{r0+n-1}")
    last = r0 + n - 1; s = last + 2
    ws.cell(row=s, column=1, value="Steps that apply this period").font = BOLD
    ws.cell(row=s, column=4, value=f'=COUNTIF(D{r0}:D{last},"Yes")')
    ws.cell(row=s + 1, column=1, value="Reviewed").font = BOLD
    ws.cell(row=s + 1, column=4, value=f'=COUNTIFS(D{r0}:D{last},"Yes",F{r0}:F{last},"Y")')
    ws.cell(row=s + 2, column=1, value="Percent reviewed").font = BOLD
    x = ws.cell(row=s + 2, column=4, value=f"=IF(D{s}=0,0,D{s+1}/D{s})"); x.number_format = "0%"
    ws.cell(row=s + 3, column=1, value="Ready to sign off").font = BOLD
    ws.cell(row=s + 3, column=4, value=f'=IF(D{s+1}=D{s},"Yes","Not yet")')
    readme(wb, "Financial controller review checklist", [
        "What it does:", "Lists the reviews a controller signs off each month and each quarter, shows which apply this period, and tracks evidence and completion.",
        "Steps:",
        "1. Type the period and say whether it is a quarter-end month in the yellow cells.",
        "2. Change the grey sample steps to fit your company. Set each step's frequency to Monthly or Quarterly.",
        "3. As you finish each review, add where the evidence is, mark Y and date it. Auditors look for that evidence.",
        "4. Ready to sign off shows Yes when every step that applies this period is reviewed.",
        "Related guide: controllertoday.com/financial-controller.html"])
    p = os.path.join(OUT, "financial-controller-checklist.xlsx"); wb.save(p); return p


if __name__ == "__main__":
    for f in (close_checklist, bs_recon, accruals, controller_checklist):
        print(f())
