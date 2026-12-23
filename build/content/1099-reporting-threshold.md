---
title: '1099 reporting threshold: what changes for payments in 2026'
slug: 1099-reporting-threshold
kind: guide
hub: close
date: Dec 21, 2026
iso: '2026-12-21'
added: '2026-12-21'
month: 2026-11
live_day: 7
keyword: 1099 reporting threshold
seo_title: '1099 reporting threshold for 2026 payments: $2,000'
description: The 1099 reporting threshold is $2,000 for 2026 payments, up from $600. What accounts payable should change in vendor setup, W-9s and year-end filing.
dek: Payments made in 2026 need a Form 1099-NEC or 1099-MISC only at $2,000 or more. What accounts payable should change in vendor setup, W-9 collection and the early 2027 filing.
why: The first filings under the new threshold are due in early 2027, and vendor master data set up for $600 will flag the wrong vendors.
---
The federal 1099 reporting threshold for Forms 1099-NEC and 1099-MISC is **$2,000 for payments made after December 31, 2025**, up from $600. The 2025 tax law known as the One Big Beautiful Bill Act made the change, and the threshold will be indexed for inflation starting in 2027. The IRS published [proposed regulations](news-irs-1099-proposed-regulations.html) in April 2026 setting out the details.

So for calendar 2026, a contractor you paid $1,500 in total doesn't need a 1099-NEC from you. A contractor you paid $2,000 does.

## What exactly changed in the 1099 reporting threshold?

| | Payments through 2025 | Payments from 2026 |
|---|---|---|
| Form 1099-NEC (nonemployee compensation) | $600 | $2,000 |
| Form 1099-MISC (rents, other income, most boxes) | $600 | $2,000 |
| Backup withholding threshold under the proposed rules | Tied to $600 | Tied to $2,000 |
| Inflation adjustment | None | From 2027 |
| Form 1099-K (third-party settlement organizations) | Was scheduled to fall | Back to more than $20,000 and more than 200 transactions |

Two points that trip people up:

- **Royalties are different.** The 1099-MISC royalty box has always had its own $10 threshold, and the 2025 law didn't change the general rule for that box. Check the form instructions for each box rather than applying $2,000 everywhere.
- **The threshold doesn't decide what is taxable.** A contractor paid $1,500 still owes tax on it. The threshold only decides whether you must file an information return.

## What should accounts payable change?

**1. Vendor master data.** Most AP systems flag 1099 vendors and compute totals against a threshold set in configuration. If yours is hard-coded at $600, it will generate forms you no longer need, which isn't wrong but adds work. Update the threshold for the 2026 tax year only; 2025 corrections still use $600. Add the check to your [month-end close checklist](month-end-close-checklist.html) for December.

**2. Keep collecting W-9s.** Collect a Form W-9 from every new US vendor at onboarding, as before. You won't know in January whether a vendor will pass $2,000 by December, and chasing W-9s in January is the most common cause of late filing.

**3. State rules.** Some states have their own thresholds for state information returns or for payment platforms. Massachusetts, for example, requires third-party settlement organizations to report payments of $600 or more to Massachusetts payees. If you file state 1099s, check each state's current rule.

**4. Year-end review.** In early January, run a report of all vendors paid $1,800 to $2,000 in 2026 and check for payments recorded under a different vendor ID or paid by card. Card and third-party network payments are reported by the payment processor on Form 1099-K, so exclude them from your own 1099-NEC totals. Our [accrual accounting guide](accrual-accounting.html) explains why year-end vendor accruals won't match these totals: 1099s count cash paid in the calendar year.


If you collect W-9s by email today, AP automation tools can collect them at supplier onboarding instead. Our [AP automation software](ap-automation-software.html) shortlist says which tools list that feature, and [BILL vs Tipalti](bill-vs-tipalti.html) compares the two that publish prices.

## A worked example

A company paid three contractors in 2026:

| Contractor | Paid by check or ACH | Paid by corporate card | 1099-NEC needed? |
|---|---|---|---|
| A | $2,400 | $0 | Yes, $2,400 |
| B | $1,700 | $600 | No. Only $1,700 counts, because card payments are reported by the card processor |
| C | $1,900 under one vendor ID, $300 under a duplicate | $0 | Yes, $2,200 once the duplicate is merged |

Contractor C is why the year-end duplicate check matters.


The filing dates are also in our [key dates calendar](key-dates.html).

## When are 2026 forms due?

Form 1099-NEC is due to the IRS and to recipients by January 31 of the following year. January 31, 2027 is a Sunday, so the deadline moves to Monday, February 1, 2027. Check the IRS's current form instructions before you file, since dates can shift.

## 1099 threshold questions

### Do I still need a W-9 from a vendor I pay less than $2,000?

Yes, collect it anyway. You may pay the vendor more later in the year, and you need the taxpayer identification number to decide on backup withholding.

### Does the $2,000 threshold apply to 2025 forms filed in early 2026?

No. It applies to payments made after December 31, 2025. Forms for 2025 payments used the $600 threshold.

### What about payments to attorneys?

Gross proceeds paid to attorneys are reported in their own box with their own rules. Check the current form instructions for that box rather than applying the general threshold.

## Sources

- [Federal Register, proposed rule REG-113229-25 (April 17, 2026)](https://www.federalregister.gov/documents/2026/04/17/2026-07519/increase-in-threshold-for-requiring-information-reporting-with-respect-to-certain-payees-extension)
- [IRS, Form 1099-K FAQs: General information](https://www.irs.gov/newsroom/form-1099-k-faqs-general-information)
- [Massachusetts DOR, Reporting requirements for third party settlement organizations](https://www.mass.gov/info-details/massachusetts-reporting-requirements-for-third-party-settlement-organizations-form-m)
- [IRS, Instructions for Forms 1099-MISC and 1099-NEC](https://www.irs.gov/instructions/i1099mec)
