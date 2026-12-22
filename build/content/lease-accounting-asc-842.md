---
title: 'ASC 842 lease accounting for lessees: a worked example'
slug: lease-accounting-asc-842
kind: guide
hub: reporting
date: Dec 21, 2026
iso: '2026-12-21'
added: '2026-12-21'
month: 2026-06
live_day: 10
keyword: ASC 842 lease accounting
seo_title: 'ASC 842 lease accounting: a lessee worked example'
description: 'ASC 842 lease accounting for lessees: what goes on the balance sheet, operating vs finance leases, discount rates and a worked example with entries.'
dek: Under ASC 842, nearly every lease longer than 12 months goes on the balance sheet. How lessees measure the liability and asset, what changes between operating and finance leases, and a worked example with the first-month entries.
why: Lease schedules are one of the most error-prone spreadsheets in the close, and modifications, renewals and discount rates are where auditors look first.
---
Under ASC 842 lease accounting, a lessee records a **lease liability** and a **right-of-use (ROU) asset** for every lease with a term over 12 months. The liability is the present value of the remaining lease payments. The asset starts at the liability, adjusted for prepaid rent, initial direct costs and incentives.

ASC 842 took effect for public business entities in fiscal years beginning after December 15, 2018, and for private companies in fiscal years beginning after December 15, 2021, after FASB deferred it in ASU 2020-05. So every GAAP reporter now applies it; the questions now are about keeping the schedule right.

## Operating lease or finance lease?

A lease is a finance lease if any one of these is true:

1. Ownership transfers to you by the end of the term.
2. You have a purchase option you are reasonably certain to exercise.
3. The term is for the major part of the asset's remaining economic life.
4. The present value of payments is substantially all of the asset's fair value.
5. The asset is so specialized it has no other use to the lessor at the end.

Otherwise it's an operating lease. Many companies use 75% for "major part" and 90% for "substantially all" as policy thresholds, carried over from the old rules.

| | Operating lease | Finance lease |
|---|---|---|
| Balance sheet | ROU asset and lease liability | ROU asset and lease liability |
| Income statement | One straight-line lease cost | Amortization of the asset plus interest on the liability, higher in early years |
| Cash flow statement | Payments in operating activities | Principal in financing activities, interest in operating activities |

## Choosing the discount rate

Use the rate implicit in the lease if you can determine it, which lessees rarely can. Otherwise use your incremental borrowing rate: what you would pay to borrow, on a secured basis, over a similar term, the amount needed to buy the asset. Private companies can elect to use a risk-free rate by class of asset, which is simpler but produces a larger liability.

Document the rate for each lease and where it came from. Auditors ask.

## ASC 842 lease accounting worked example: an office lease

A company signs a 5-year office lease starting January 1, 2026. Rent is $10,000 a month, paid at the start of each month, rising 3% each year. There are no incentives or initial direct costs. The incremental borrowing rate is 6% a year (0.5% a month).

Total payments over the term are $637,096. Discounting each monthly payment at 0.5% gives a present value of about $550,000, which is both the opening liability and the opening ROU asset. (Your lease software or a spreadsheet does this calculation; the figure here is rounded.)

**Commencement entry:**

| Account | Debit | Credit |
|---|---|---|
| Right-of-use asset, operating | 550,000 | |
| Operating lease liability | | 550,000 |

**Each month:** the straight-line lease cost is $637,096 ÷ 60 = $10,618. You pay $10,000 cash in year one. The liability falls by the payment less the interest accretion, and the ROU asset is the balancing figure so that total expense equals $10,618.

| Account (January 2026) | Debit | Credit |
|---|---|---|
| Lease cost | 10,618 | |
| Operating lease liability | 10,000 | |
| Cash | | 10,000 |
| Operating lease liability (interest accretion, about 0.5% of the balance after the payment) | | 2,700 |
| Right-of-use asset (balancing amount) | | 7,918 |

The exact split comes from the schedule, but the pattern holds: one expense line, straight-line, for the life of the lease.

## Where lease accounting goes wrong after day one

- **Modifications.** An extension, a change in space or a rent concession is a modification. Remeasure the liability with a new discount rate at the modification date.
- **Renewal options.** Include renewal periods when you are reasonably certain to exercise them. Revisit that judgment when something changes, such as a big leasehold improvement.
- **Embedded leases.** Contracts for data center space, dedicated equipment at a supplier or fleet services can contain a lease even if no one calls them one.
- **Lease entries in the close.** Book the monthly entries from the schedule as part of your [month-end close checklist](month-end-close-checklist.html), and reconcile the liability like any other account under your [balance sheet reconciliation process](balance-sheet-reconciliation-process.html).
- **Short-term election.** Leases of 12 months or less can stay off the balance sheet if you elect it by asset class. A lease with a renewal you are likely to take isn't short-term.

## What to have ready for the audit

A schedule of every lease with the start date, term, payments, discount rate and classification; copies of new and modified leases; and a roll-forward of the ROU asset and liability that ties to the trial balance. Our [year-end audit preparation guide](year-end-audit-preparation.html) lists leases among the PBC items, and our [GAAP accounting explainer](gaap-accounting.html) shows where Topic 842 sits in the Codification.

## Common lease questions

### Do I need to put a 12-month lease on the balance sheet?

Not if you elect the short-term lease exemption for that class of asset and the lease has no purchase option you are reasonably certain to exercise. A lease of exactly 12 months qualifies; one with a likely renewal does not.

### Can a private company use the risk-free rate for all leases?

It can elect the risk-free rate by class of underlying asset. The election produces a higher liability than the incremental borrowing rate, which matters if you have debt covenants based on leverage.

### How do I account for free rent in the first months?

It's part of the lease payments. Include the free months in the payment schedule; the present value falls and the straight-line cost spreads the benefit over the full term.

## Sources

- [Deloitte, FASB defers effective dates of revenue and leasing standards for certain entities (June 2020)](https://dart.deloitte.com/USDART/home/publications/archive/deloitte-publications/heads-up/2020/fasb-defers-effective-dates-revenue-leases)
- [Deloitte, Roadmap: Leasing, chapter 1 overview](https://dart.deloitte.com/USDART/home/codification/broad-transactions/asc842-10/roadmap-leasing/chapter-1-overview/1-2-overview)
- [FASB Accounting Standards Codification, Topic 842](https://asc.fasb.org/)
