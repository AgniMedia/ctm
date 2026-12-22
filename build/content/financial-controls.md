---
title: 'Financial controls: a control matrix for mid-size companies'
slug: financial-controls
kind: guide
hub: reporting
pillar: sox-compliance-guide
date: Dec 21, 2026
iso: '2026-12-21'
added: '2026-12-21'
month: 2026-08
live_day: 3
keyword: financial controls
seo_title: 'Financial controls: a matrix for mid-size companies'
description: 'Financial controls for mid-size companies: a control matrix by process, the COSO framework, preventive vs detective controls and evidence auditors accept.'
dek: Financial controls are the checks that keep the numbers right and the cash safe. A control matrix for a mid-size company by process, how COSO organizes them, and how to tell a working control from one that only exists on paper.
why: Private companies face lender, buyer and audit questions about controls, and public companies report on them every year, so the same list does double duty.
---
Financial controls are the policies and checks that make sure transactions are authorized, recorded accurately and on time, and that assets are protected. Internal control over financial reporting (ICFR) is the subset that bears on the financial statements. Public companies assess ICFR every year under the Sarbanes-Oxley Act; private companies don't have to, but lenders, buyers and auditors still ask.

## How COSO organizes controls

Most US companies use COSO's *Internal Control, Integrated Framework* (2013). It has five components, supported by 17 principles:

| Component | In plain terms | Example |
|---|---|---|
| Control environment | Tone, structure, competence | Board oversight, a code of conduct, qualified staff |
| Risk assessment | What could go wrong in the numbers | Annual review of significant accounts and fraud risks |
| Control activities | The checks themselves | Approvals, reconciliations, segregation of duties |
| Information and communication | Reliable data and reporting lines | System reports you can trust, a tip line |
| Monitoring | Checking the checks work | Internal audit, management testing |

In 2026 COSO published [guidance on generative AI](news-coso-generative-ai-controls.html) that maps AI risks to the same framework.

## Preventive or detective financial controls?

A **preventive** control stops an error before it is recorded: a three-way match before payment, a system limit on who can create vendors. A **detective** control finds an error after it happens: a bank reconciliation, a review of journal entries over a threshold. Good designs use both, because preventive controls can be bypassed and detective controls catch things late.

## A control matrix for a mid-size company

This is a starting list, not a complete one. Scale it to your risks.

| Process | Risk | Control | Type | Frequency |
|---|---|---|---|---|
| Cash | Unauthorized payment | Dual approval for wires above a set amount | Preventive | Each payment |
| Cash | Errors or theft go unnoticed | Bank reconciliation prepared and reviewed by people who can't move cash | Detective | Monthly |
| Purchasing and AP | Payment to fake vendor | Vendor master changes approved and reviewed by someone outside AP | Preventive | Each change |
| Purchasing and AP | Paying for goods not received | Three-way match of PO, receipt and invoice | Preventive | Each invoice |
| Revenue and AR | Revenue in the wrong period | Cut-off review of shipments and invoices around month-end | Detective | Monthly |
| Revenue and AR | Unauthorized credit memos | Credit memo approval above a threshold | Preventive | Each memo |
| Payroll | Ghost employees, unauthorized raises | HR changes approved; payroll register reviewed against headcount | Both | Each payroll |
| Close | Wrong or unauthorized journal entries | Manual entries above a threshold reviewed by someone other than the preparer | Detective | Monthly |
| Close | Balances not supported | Balance sheet reconciliations with preparer and reviewer sign-off | Detective | Monthly |
| IT | Inappropriate system access | User access review for the ERP and bank portals | Detective | Quarterly |

## Segregation of duties in a small team

With five people in accounting you can't separate everything. Separate the things that let one person both take money and hide it: creating vendors and paying them, moving cash and reconciling the bank, recording payroll changes and approving payroll. Where you can't separate, add a review by the controller or CFO and keep evidence that it happened.


In accounts payable, the riskiest step is a change to a supplier's bank details. If your AP tool lets one person make that change and release payment, that is a gap; our [BILL vs Tipalti](bill-vs-tipalti.html) comparison notes which plans add a second approver.

## Working control or paper control?

A control only counts if it operates and someone can show it did. Three tests:

1. **Evidence.** Is there a signature, a system log or a dated sign-off? A review no one can prove happened didn't happen.
2. **Precision.** Would the review catch an error that matters? "Reviewed the P&L for reasonableness" catches little; "investigated every line that moved more than 10% and $50,000 from the prior month" catches more.
3. **Information.** Is the report the reviewer relies on complete and accurate? Auditors test this too.

## Where to go next

Public company controllers should read our [SOX compliance guide](sox-compliance-guide.html) and [material weakness guide](material-weakness-internal-control.html). For reconciliations, see the [balance sheet reconciliation process](balance-sheet-reconciliation-process.html). If you are worried a control has already failed, our [forensic accounting guide](forensic-accounting.html) covers the first steps.

## Sources

- [Journal of Accountancy, COSO issues updated internal control framework (May 2013)](https://www.journalofaccountancy.com/news/2013/may/20137970.html)
- [COSO, Achieving effective internal control over generative AI (2026)](https://www.coso.org/generative-ai)
