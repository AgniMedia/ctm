import re, sys
SPEC = {
 "month-end-close-process": dict(
   title="The month-end close process: a guide for controllers at mid-size companies",
   seo_title="Month-end close process: a controller's guide",
   description="How the month-end close process works at mid-size companies: the four phases, who owns what, the key controls, benchmarks and how to close faster.",
   rep=[("**The short answer:** the month-end close is the set of steps", "**The short answer:** the month-end close process is the set of steps"),
        ("## The four phases of the close", "## The four phases of the month-end close process"),
        ("- Check covenant calculations if your debt has them.", "- Check covenant calculations if your debt has them."),
        ("A faster close is only worth it if the numbers stay right.", "Watch the rules on debt, too: FASB has [proposed a simpler test for debt with subjective acceleration clauses](news-fasb-subjective-acceleration-clauses.html), which affects when loans move to current liabilities at month-end.\n\nA faster close is only worth it if the numbers stay right.")]),
 "month-end-close-checklist": dict(
   seo_title="Month-end close checklist, day by day",
   description="A day-by-day month-end close checklist for mid-size companies: subledgers, entries, reconciliations, review and reporting, with owners and due days.",
   rep=[("## How to use this checklist", "## How to use this month-end close checklist"),
        ("- [ ] Check covenant calculations if your debt has them.", "- [ ] Check covenant calculations if your debt has them. FASB has [proposed changes to how covenant breaches are disclosed](news-fasb-subjective-acceleration-clauses.html).")]),
 "how-long-should-month-end-close-take": dict(
   seo_title="How long should the month-end close take?",
   description="How long should the month-end close take? The median is 6.0 days in APQC's benchmark. What it measures, what adds days, and when a faster close pays.",
   rep=[("**The short answer:** the median organization takes", "**The short answer:** how long should the month-end close take? The median organization takes"),
        ("## What drives the number of days", "## How long should the month-end close take at your company?"),
        ("## How teams cut days\n\n1.", "## How teams cut days\n\nOur [guide to the month-end close process](month-end-close-process.html) covers each phase in detail.\n\n1.")]),
 "balance-sheet-reconciliation-process": dict(
   title="Balance sheet reconciliation: process and controls",
   seo_title="Balance sheet reconciliation: process and controls",
   description="How to do balance sheet reconciliation each month: the five steps, what counts as support, ranking accounts by risk, and what auditors test.",
   rep=[("**The short answer:** a balance sheet reconciliation compares", "**The short answer:** balance sheet reconciliation compares"),
        ("## The five steps", "## Balance sheet reconciliation in five steps"),
        ("which include reconciliation reviews.", "which include reconciliation reviews. Our guide to [material weaknesses](material-weakness-internal-control.html) covers what auditors look for, and the [month-end close process](month-end-close-process.html) guide shows where reconciliations fit.")]),
 "sox-compliance-guide": dict(
   title="SOX compliance and ICFR for mid-size public companies: a controller's guide",
   seo_title="SOX compliance and ICFR: a guide for controllers",
   description="SOX compliance for mid-size public companies: what Sections 302 and 404 require, who needs an auditor's ICFR opinion, and where companies fall short.",
   rep=[("**The short answer:** the Sarbanes-Oxley Act requires every public company", "**The short answer:** SOX compliance starts with the Sarbanes-Oxley Act, which requires every public company"),
        ("## Right-sizing the program", "## Right-sizing your SOX compliance program"),
        ("Auditors that give an opinion on ICFR follow PCAOB standard AS 2201.", "Auditors that give an opinion on ICFR follow PCAOB standard AS 2201. The PCAOB itself is funded mostly by public companies: see our news on the [PCAOB 2027 budget](news-pcaob-2027-budget.html). Audit firms also work under a new quality control standard, [QC 1000, effective December 15, 2026](news-qc-1000-effective.html).")]),
 "10-k-10-q-filing-deadlines": dict(
   title="10-K filing deadline and 10-Q deadlines by filer status",
   seo_title="10-K filing deadline and 10-Q deadlines by filer status",
   description="The 10-K filing deadline is 60, 75 or 90 days after year-end, set by filer status. Plus 10-Q deadlines, how status is set and what if you're late.",
   rep=[("**The short answer:** the 10-K is due 60 days after fiscal year-end", "**The short answer:** the 10-K filing deadline is 60 days after fiscal year-end"),
        ("## The deadlines", "## 10-K filing deadline and 10-Q deadlines"),
        ("- **Earnings releases:**", "- **XBRL tags:** filings are tagged with the FASB's taxonomies; the [2027 taxonomies](news-fasb-2027-taxonomies.html) were released in December 2026.\n- **Earnings releases:**"),
        ("It is not final. See [what the proposal means for controllers](sec-semiannual-reporting.html).", "It is not final, and the FASB has started a [project on reporting frequency](news-fasb-reporting-frequency-project.html). See [what the proposal means for controllers](sec-semiannual-reporting.html)."),
        ("4. Set your year-end close sign-off before that, with a buffer.", "4. Set your year-end close sign-off before that, with a buffer. Our article on [how long the month-end close should take](how-long-should-month-end-close-take.html) helps size it.")]),
 "material-weakness-internal-control": dict(
   seo_title="Material weakness in internal control, explained",
   description="What a material weakness in internal control is, how it differs from a significant deficiency, what KPMG's data shows, and how companies fix one.",
   rep=[("## What the numbers show", "## Material weakness numbers: what the data shows"),
        ("- **Review controls without precision**: a reviewer looked at a reconciliation or estimate but had no threshold and left no evidence of what was checked.", "- **Review controls without precision**: a reviewer looked at a reconciliation or estimate but had no threshold and left no evidence of what was checked. See our guide to [balance sheet reconciliation](balance-sheet-reconciliation-process.html)."),
        ("5. **Test and conclude.** Management tests the controls and, for 404(b) filers, the auditor tests them too.", "5. **Test and conclude.** Management tests the controls and, for 404(b) filers, the auditor tests them too. Audit firms now work under the PCAOB's [QC 1000 quality control standard](news-qc-1000-effective.html).")]),
 "sec-semiannual-reporting": dict(
   seo_title="SEC semiannual reporting proposal explained",
   description="The SEC's semiannual reporting proposal would let companies file Form 10-S instead of 10-Qs. Where it stands and what controllers can prepare now.",
   rep=[("**The short answer:** on May 5, 2026, the SEC proposed letting public companies file", "**The short answer:** under the SEC's semiannual reporting proposal of May 5, 2026, public companies could file"),
        ("instead of 10-Qs for the first and third quarters. A company would choose", "instead of 10-Qs for the first and third quarters. A company would choose"),
        ("## What would change for the controller", "## What semiannual reporting would change for the controller"),
        ("- **Controls testing timing shifts.** SOX testing plans built around quarterly cycles would need a new calendar.", "- **Controls testing timing shifts.** SOX testing plans built around quarterly cycles would need a new calendar. See our [guide to SOX compliance](sox-compliance-guide.html).")]),
 "ai-in-accounting-guide": dict(
   seo_title="AI in accounting: uses and controls",
   description="AI in accounting for controllers: where it works in the close today, how to evaluate a tool, the risks, and the controls the SEC now expects.",
   rep=[("**The short answer:** AI is most useful in accounting today for work", "**The short answer:** AI in accounting is most useful today for work"),
        ("## Where AI is used in accounting today", "## Where AI in accounting is used today"),
        ("The December 2026 staff statement creates no new rules but says how existing ones apply. In summary:", "The December 2026 staff statement creates no new rules but says how existing ones apply. Our [news story on the SEC chief accountant's statement](news-sec-chief-accountant-ai-statement.html) has the short version. In summary:")]),
 "ai-financial-reporting-icfr": dict(
   seo_title="AI in financial reporting: the SEC statement and ICFR",
   description="What the SEC chief accountant's December 2026 statement on AI in financial reporting means for ICFR, with a six-step plan for year-end.",
   rep=[("## What the statement is, and isn't", "## What the SEC statement on AI in financial reporting is, and isn't"),
        ("- It **creates no new obligations** but explains how existing ones apply.", "- It **creates no new obligations** but explains how existing ones apply. See our [news story](news-sec-chief-accountant-ai-statement.html) for the summary and our [guide to SOX compliance](sox-compliance-guide.html) for the rules it builds on."),
        ("Many teams will find tools they didn't know were in use, such as AI features switched on inside existing software.", "Many teams will find tools they didn't know were in use, such as AI features switched on inside existing software. Our [guide to AI in accounting](ai-in-accounting-guide.html) lists the common uses."),
        ("Expect those questions this year.", "Expect those questions this year. A control failure here can become a [material weakness](material-weakness-internal-control.html) like any other.")]),
 "financial-close-software": dict(
   seo_title="Financial close software: categories and how to choose",
   description="Financial close software explained: close management, reconciliation, consolidation, AP automation and AI add-ons, and how to run a fair trial.",
   rep=[("## The main categories", "## The main categories of financial close software")]),
 "asu-2025-06-internal-use-software": dict(
   seo_title="ASU 2025-06: internal-use software changes explained",
   description="ASU 2025-06 removes project stages from internal-use software accounting. What changes, the new capitalization test, and the 2028 effective date.",
   rep=[("## What changes", "## What ASU 2025-06 changes"),
        ("6. **Update the capitalization policy** and the controls around it, including who approves the funding commitment that starts capitalization.", "6. **Update the capitalization policy** and the controls around it, including who approves the funding commitment that starts capitalization. For AI projects, see our [guide to AI in accounting](ai-in-accounting-guide.html); for buying rather than building, see [financial close software](financial-close-software.html). Capitalized software also falls under your [SOX compliance](sox-compliance-guide.html) controls if you're public.")]),
 "controller-career-path": dict(
   seo_title="Controller career path: staff accountant to CFO",
   description="The controller career path from staff accountant to controller, CAO and CFO: what each level is judged on, pay data from BLS and Robert Half, and skills.",
   rep=[("**The short answer:** the usual path in a company's accounting team runs", "**The short answer:** the usual controller career path runs"),
        ("## The levels, and what each is judged on", "## The controller career path, level by level"),
        ("5. **People leadership.** Hiring, developing and keeping accountants, which matters more as fewer graduates enter the field.", "5. **People leadership.** Hiring, developing and keeping accountants, which matters more as fewer graduates enter the field. See [why the role of the controller keeps growing](role-of-the-controller.html).")]),
 "accounting-department-structure": dict(
   seo_title="Accounting department structure and org charts",
   description="How accounting department structure changes from $50M to $2B in revenue, with org charts, who reports to whom, and when to add each role.",
   rep=[("**The short answer:** most accounting departments are built around the controller,", "**The short answer:** accounting department structure usually centers on the controller,"),
        ("## Structure and controls", "## Accounting department structure and controls"),
        ("- The assistant controller becomes the key role for running the close.", "- The assistant controller becomes the key role for running the close. See the [controller career path](controller-career-path.html) for how people move up."),
        ("- A chief accounting officer often sits above the corporate controller and signs SEC filings as principal accounting officer.", "- A chief accounting officer often sits above the corporate controller and signs SEC filings as principal accounting officer. See [controller vs CFO vs CAO](controller-vs-cfo.html)."),
        ("| SOX or controls manager | Preparing for an IPO, or your first 404(a) assessment is a year away |", "| SOX or controls manager | Preparing for an IPO, or your first 404(a) assessment is a year away; see our [SOX compliance guide](sox-compliance-guide.html) |")]),
 "controller-job-description": dict(
   seo_title="Controller job description: duties, skills and pay",
   description="A controller job description for mid-size companies: duties, skills and credentials employers ask for, a template, and pay from BLS and Robert Half.",
   rep=[("**The short answer:** a controller runs a company's accounting:", "**The short answer:** every controller job description comes down to this: a controller runs a company's accounting:"),
        ("## A sample job description", "## A sample controller job description"),
        ("BLS projects financial manager jobs to grow 10% from 2025 to 2035, which it calls much faster than average.", "BLS projects financial manager jobs to grow 10% from 2025 to 2035, which it calls much faster than average. See the [controller career path](controller-career-path.html) for how pay grows with each level.")]),
 "controller-vs-cfo": dict(
   title="Controller vs CFO vs CAO: how the roles differ",
   seo_title="Controller vs CFO vs CAO: how the roles differ",
   description="Controller vs CFO: the controller owns the accounting, the CFO owns finance and capital, and the CAO sits between. Who does what, and who signs the 10-K.",
   rep=[("**The short answer:** the **controller** owns the accounting:", "**The short answer:** controller vs CFO comes down to scope. The **controller** owns the accounting:"),
        ("## Side by side", "## Controller vs CFO vs CAO, side by side"),
        ("## Moving from controller to CFO", "## Moving from controller to CFO\n\nTo see how the move plays out, read our [CPA vs CMA guide](cpa-vs-cma.html) on credentials and our [controller job description](controller-job-description.html) on what each role is judged on.")]),
 "cpa-vs-cma": dict(
   title="CPA vs CMA: which certification should a controller get?",
   seo_title="CPA vs CMA for controllers: which to get",
   description="CPA vs CMA for controllers: requirements, exam structure, the new CPA licensure path and which certification fits which accounting career.",
   rep=[("**The short answer:** the **CPA** is a state license", "**The short answer:** in the CPA vs CMA choice, the **CPA** is a state license"),
        ("## Side by side", "## CPA vs CMA, side by side"),
        ("- **Both:** useful for controllers who want to move into the CFO seat at a mid-size company, where the role spans accounting and planning.", "- **Both:** useful for controllers who want to move into the CFO seat at a mid-size company, where the role spans accounting and planning.\n\nOur [controller career path](controller-career-path.html) and [controller job description](controller-job-description.html) show where credentials matter most."),
        ("For controllers, that means hiring stays hard, and supporting staff through a credential can help keep them.", "For controllers, that means hiring stays hard, and supporting staff through a credential can help keep them. See [why the role of the controller keeps growing](role-of-the-controller.html) and how to [structure the accounting department](accounting-department-structure.html) around it.")]),
 "role-of-the-controller": dict(
   keyword="role of the controller",
   title="The role of the controller keeps getting bigger. Here's the data",
   seo_title="The role of the controller keeps growing: the data",
   description="Public data shows why the role of the controller keeps growing: more demand, fewer new accountants, AI oversight and new FASB and SEC rules.",
   rep=[("Put public data side by side and a pattern shows. The job is growing,", "Put public data side by side and a pattern shows. The role of the controller is growing,"),
        ("## What controllers do with it", "## How the role of the controller is changing")]),
 "news-sec-chief-accountant-ai-statement": dict(
   seo_title="SEC chief accountant statement on AI in reporting",
   description="The SEC chief accountant's December 3 staff statement says AI tools that feed the financials belong in ICFR, and a human must stand behind the numbers.",
   rep=[("Our guide to [what the statement means for ICFR](ai-financial-reporting-icfr.html) goes through it step by step.", "Our guide to [what the statement means for ICFR](ai-financial-reporting-icfr.html) goes through it step by step, and our [guide to AI in accounting](ai-in-accounting-guide.html) covers the tools.")]),
 "news-pcaob-2027-budget": dict(
   title="SEC approves PCAOB 2027 budget; public companies pay $311.6 million",
   seo_title="PCAOB 2027 budget and support fee approved",
   rep=[("The SEC approved the Public Company Accounting Oversight Board's 2027 budget and accounting support fee on December 14, 2026. The budget is", "The SEC approved the PCAOB 2027 budget and accounting support fee on December 14, 2026. The Public Company Accounting Oversight Board's budget is"),
        ("The announcement does not show how the fee is split among individual companies.", "The announcement does not show how the fee is split among individual companies.\n\n**Related:** the PCAOB's [QC 1000 standard for audit firms](news-qc-1000-effective.html) took effect the next day. Our [guide to SOX compliance](sox-compliance-guide.html) explains how the PCAOB's standards reach your audit.")]),
 "news-fasb-2027-taxonomies": dict(
   seo_title="FASB releases 2027 taxonomies for XBRL",
   rep=[("for Cryptoassets, debt modifications and commodities inventories.", "for Cryptoassets, debt modifications and commodities inventories."),
        ("including cryptoassets, debt modifications and commodities inventories.", "including cryptoassets, debt modifications and commodities inventories.\n\n**Related:** the XBRL tags go into your 10-K and 10-Q; see our guide to [10-K filing deadlines](10-k-10-q-filing-deadlines.html). FASB also started a [project on reporting frequency](news-fasb-reporting-frequency-project.html) the same week.")]),
 "news-qc-1000-effective": dict(
   title="PCAOB's QC 1000 quality control standard takes effect for audit firms",
   seo_title="PCAOB QC 1000 takes effect December 15, 2026",
   rep=[("That is an expectation, not something the PCAOB has said.", "That is an expectation, not something the PCAOB has said.\n\n**Related:** the SEC approved the [PCAOB 2027 budget](news-pcaob-2027-budget.html) the day before. Our guides to [SOX compliance](sox-compliance-guide.html) and [material weaknesses](material-weakness-internal-control.html) cover what auditors test.")]),
 "news-fasb-reporting-frequency-project": dict(
   title="FASB starts a reporting frequency project so GAAP fits semiannual reporting",
   seo_title="FASB adds reporting frequency project",
   rep=[("to add a project to its agenda that keeps US GAAP neutral to how often a company files financial reports.", "to add a project to its agenda that keeps US GAAP neutral to reporting frequency, meaning how often a company files financial reports."),
        ("Our explainer on [semiannual reporting](sec-semiannual-reporting.html) covers what controllers can prepare now.", "Our explainer on [semiannual reporting](sec-semiannual-reporting.html) covers what controllers can prepare now, and our guide to [10-K filing deadlines](10-k-10-q-filing-deadlines.html) has today's dates.")]),
 "news-fasb-subjective-acceleration-clauses": dict(
   seo_title="FASB proposal on subjective acceleration clauses",
   description="FASB proposes that debt with subjective acceleration clauses turn current only when a lender demands repayment. Comments are due February 16, 2027.",
   rep=[("Comments are due February 16, 2027. The proposal does not yet include an effective date.", "Comments are due February 16, 2027. The proposal does not yet include an effective date.\n\n**Related:** covenant checks belong in the [month-end close checklist](month-end-close-checklist.html), and our [guide to the month-end close process](month-end-close-process.html) shows where debt classification fits.")]),
}
import os
for slug, sp in SPEC.items():
    p = f"{slug}.md"; s = open(p).read()
    head, body = s.split("\n---\n", 1)
    lines = head.splitlines()
    def setf(k, v):
        nonlocal_lines = [l for l in lines if not l.startswith(k + ":")]
        lines[:] = nonlocal_lines + [f"{k}: {v}"]
    for k in ("title", "seo_title", "description", "keyword"):
        if k in sp: setf(k, '"' + sp[k] + '"' if ":" in sp[k] or sp[k].startswith('"') else sp[k])
    for old, new in sp.get("rep", []):
        if old == new: continue
        if old not in body: print("MISSING", slug, old[:60]); continue
        body = body.replace(old, new, 1)
    open(p, "w").write("\n".join(lines) + "\n---\n" + body)
print("done")
