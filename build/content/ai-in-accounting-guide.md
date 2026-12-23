---
title: 'AI in accounting: what controllers can use today and how to control it'
slug: ai-in-accounting-guide
kind: pillar
hub: systems
date: Dec 21, 2026
iso: '2026-12-21'
added: '2026-12-21'
month: 2026-08
live_day: 2
keyword: AI in accounting
seo_title: 'AI in accounting: uses and controls'
description: 'AI in accounting for controllers: where it works in the close today, how to evaluate a tool, the risks, and the controls the SEC now expects.'
dek: Where AI is actually used in the close and reporting, what it's good and bad at, how to evaluate a tool, and the controls the SEC now expects around it.
why: AI tools are arriving in the close whether or not finance chose them. The controller decides where they're trusted, how they're checked and what evidence is kept.
---
AI in accounting is most useful today for work that is high-volume, rule-based and easy to check: matching transactions, coding invoices, drafting accruals and variance commentary, and summarizing contracts and policies. It is least reliable where judgment matters and errors are hard to spot. On December 3, 2026, the SEC's chief accountant said in a staff statement that management stays accountable for AI-assisted reporting and that an AI tool that could be a source of misstatement is likely relevant to the risk assessment for internal control over financial reporting.

This guide covers where AI fits, how to evaluate a tool, the risks, the controls, and what it means for your team.

## Where AI in accounting is used today

The SEC statement describes current use as mostly productivity tools, with some use inside close processes and controls, often bought from third parties. Common uses for a mid-size accounting team:

| Area | What AI does | How easy to check |
|---|---|---|
| Accounts payable | Reads invoices, codes them to accounts, flags duplicates | Easy: compare with the invoice |
| Reconciliations | Matches bank, card and intercompany transactions; suggests explanations | Easy for matches, harder for explanations |
| Journal entries | Drafts recurring entries and accruals from data and prior months | Medium: needs a reviewer who knows the business |
| Flux analysis | Writes first-draft commentary on variances | Medium: the numbers are right, the reasons may not be |
| Research | Summarizes accounting guidance and contracts | Hard: errors can be subtle and confident |
| Disclosures | Drafts footnote and MD&A text | Hard: must be checked line by line |
| Controls | Runs tests on full populations instead of samples | Medium: the test logic needs review |

## What AI is good and bad at

**Good at:** reading documents, finding patterns across large volumes, drafting text in a known format, and doing the same task the same way many times.

**Bad at:** knowing when it's wrong, explaining exactly why it gave an answer, handling situations unlike its training, and judgment on unusual transactions. Some tools give different answers to the same question when run twice.

The SEC statement lists traits that create risk: opacity, probabilistic behavior, systems that change over time, and agentic tools that take several steps on their own.

## How to evaluate an AI tool

Ask every vendor the same questions:

1. **What exactly does it do, step by step?** "AI-powered close" is not an answer.
2. **What data does it use and where does that data go?** Check whether your data trains the vendor's models.
3. **How do we check its output?** Ask to see the review screen and what evidence it keeps.
4. **What's its accuracy on data like ours?** Run a trial on your own past months and count errors yourself.
5. **What happens when the model changes?** Ask how you're told about updates and whether results can shift.
6. **What assurance reports do you have?** A SOC 1 Type II report covers controls relevant to financial reporting. The SEC statement says SOC 2 reports or ISO 42001 certifications may help assess risk but may not show that controls work.
7. **What does it really cost?** Price per entity, per user, per transaction or per outcome can differ a lot at your volume.

Our guide to [financial close software](financial-close-software.html) explains how AI features fit into the main tool categories.

## The risks to manage

- **Wrong answers that look right.** The biggest risk is an error a reviewer doesn't catch because the output looks confident and complete.
- **Automation bias.** People stop checking closely once a tool is usually right. The SEC statement names overreliance as a risk.
- **Drift.** A model's performance can change over time as data or the model changes.
- **Data quality.** Bad input data produces bad output faster.
- **Evidence gaps.** If you can't show what the tool did and who reviewed it, auditors can't rely on it.
- **Vendor risk.** The vendor may use other AI providers that its own assurance report doesn't cover.

## The controls the SEC expects

The December 2026 staff statement creates no new rules but says how existing ones apply. Our [news story on the SEC chief accountant's statement](news-sec-chief-accountant-ai-statement.html) has the short version. In summary:

- **Keep an inventory** of AI tools used in financial reporting and ICFR, and update it.
- **Assess risk** for each: could it be a source of misstatement, even if a person re-performs its work?
- **Design controls** at the entity level, in IT general controls and in the process, including human oversight.
- **Govern data** that goes into the tools.
- **Test before use and monitor after**, and watch for overreliance.
- **Keep evidence** over the tool's life.
- **Review third-party reports**, mainly SOC 1 Type II, and know which responsibilities are yours.
- **Get comfortable before signing** the SOX 302 and 906 certifications.

The statement's core line is that AI can help with much of the work but "a human must always stand behind the numbers." Our article on [what the statement means for ICFR](ai-financial-reporting-icfr.html) turns this into a step-by-step plan.

## A simple AI policy for the accounting team

A one-page policy covers most of what a mid-size team needs:

- Which tools are approved, and for what tasks.
- What data may and may not be put into them.
- Who reviews AI output, and what the reviewer must check and record.
- Which uses are not allowed, for example final disclosure text without line-by-line review.
- How new tools get approved, including by IT and the controller.

## What it means for your team

AI shifts accounting work from preparing to reviewing. That raises the value of people who understand the business, can spot when a number is wrong and can explain why. Our read is that teams will need fewer hours on data entry and matching, and more skill in review, systems and analysis. Plan training around reviewing AI output well, not just using the tools.

## Read next

- [Using AI in financial reporting: what the SEC statement means for ICFR](ai-financial-reporting-icfr.html)
- [Financial close software: the main categories and how to choose](financial-close-software.html)
- [ASU 2025-06 and internal-use software: what changes and when](asu-2025-06-internal-use-software.html)

## FAQ

**Will AI replace accountants?** It is replacing some tasks, mainly data entry and matching. The SEC staff statement says a person must stay accountable for the numbers, which keeps review and judgment with people.

**Does using AI in the close need SOX controls?** If the tool could be a source of misstatement in a public company's financial statements, the SEC statement says it is likely relevant to the ICFR risk assessment, with controls in proportion to the risk.

**Where should a mid-size team start?** With a use that's high-volume and easy to check, such as invoice coding or bank matching, and a clear review step.

## Sources

- [SEC, Responsible Use of Super Intelligence in Financial Reporting: The Guiding Principles Still Hold (December 3, 2026)](https://www.sec.gov/newsroom/speeches-statements/hohl-statement-responsible-use-of-super-intelligence-in-financial-reporting-the-guiding-principles-still-hold-120326)
- [Debevoise & Plimpton summary, Harvard Law School Forum on Corporate Governance (December 18, 2026)](https://corpgov.law.harvard.edu/2026/12/18/sec-chief-accountant-issues-guidance-on-use-of-ai-in-financial-reporting/)
