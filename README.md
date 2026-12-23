<div align="center">

# Awesome Craft PersonalFinance [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.

<img src="assets/craft-personalfinance.svg" alt="Pixel-art evening workshop with a small house model, an open ledger and coin stacks on a wooden workbench, labelled CRAFT FINANCE" width="100%">

![Tools](https://img.shields.io/badge/tools-44-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-316.3k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-PersonalFinance?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-PersonalFinance?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance/commits/main)

</div>

This list covers open-source tools for tracking a household budget, keeping a ledger, comparing a mortgage with rent, filing a personal tax return, splitting shared bills and managing a small rental. It is not investment, tax or legal advice, and a calculator that models a thirty-year buy-versus-rent path is only a model. Descriptions come from each project's own README. Bank connections in several apps go through third-party providers; check those terms before you connect an account. Business invoicing, ERP and Malaysian e-invoice tools are listed in Awesome Craft and Awesome Craft Malaysia rather than repeated here. Automated trading and leverage bots belong in Awesome Craft Web3 and Awesome Craft Hyperliquid. Every GitHub entry below was checked on 2026-11-21.

## Contents

- [Dashboard](#dashboard)
- [Budgeting and money trackers](#budgeting-and-money-trackers)
- [Bookkeeping and plain-text accounting](#bookkeeping-and-plain-text-accounting)
- [Investment and portfolio trackers](#investment-and-portfolio-trackers)
- [Market data and research](#market-data-and-research)
- [Mortgage, housing and rental management](#mortgage-housing-and-rental-management)
- [Shared expenses](#shared-expenses)
- [Subscriptions, receipts and coupons](#subscriptions-receipts-and-coupons)
- [Tax filing](#tax-filing)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">44</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">316.3k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">35.3k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">37/44</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">14</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-21. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-21. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-21. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">316.3k</span>) and combined forks (<span class="ev-est">35.3k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (44 of 44 entries for stars, 44 of 44 for forks).
- Pushed in the last 30 days (<span class="ev-est">37/44</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-22. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>OpenBB</b></td><td>Market data and research</td><td align="right"><span class="ev-fact">75.6k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Maybe</b></td><td>Budgeting and money trackers</td><td align="right"><span class="ev-fact">54.2k</span></td><td><code>██████████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Actual</b></td><td>Budgeting and money trackers</td><td align="right"><span class="ev-fact">30.4k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">4</td><td><b>yfinance</b></td><td>Market data and research</td><td align="right"><span class="ev-fact">26.0k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">5</td><td><b>Firefly III</b></td><td>Budgeting and money trackers</td><td align="right"><span class="ev-fact">25.3k</span></td><td><code>███████</code></td></tr>
<tr><td align="center">6</td><td><b>Sure</b></td><td>Budgeting and money trackers</td><td align="right"><span class="ev-fact">16.9k</span></td><td><code>████</code></td></tr>
<tr><td align="center">7</td><td><b>Ghostfolio</b></td><td>Investment and portfolio trackers</td><td align="right"><span class="ev-fact">9.7k</span></td><td><code>███</code></td></tr>
<tr><td align="center">8</td><td><b>Wealthfolio</b></td><td>Investment and portfolio trackers</td><td align="right"><span class="ev-fact">9.7k</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>Wallos</b></td><td>Subscriptions, receipts and coupons</td><td align="right"><span class="ev-fact">8.9k</span></td><td><code>██</code></td></tr>
<tr><td align="center">10</td><td><b>Beancount</b></td><td>Bookkeeping and plain-text accounting</td><td align="right"><span class="ev-fact">6.2k</span></td><td><code>██</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Budgeting and money trackers" : 141280
    "Bookkeeping and plain-text accounting" : 27900
    "Investment and portfolio trackers" : 27673
    "Market data and research" : 101579
    "Mortgage, housing and rental management" : 1310
    "Shared expenses" : 5187
    "Subscriptions, receipts and coupons" : 9688
    "Tax filing" : 1689
```

### Licences

![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-15-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-8-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-7-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-6-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-4-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-2-64748b?style=flat-square) ![EPL-1.0](https://img.shields.io/badge/EPL--1.0-1-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, source-available or open-core projects, official mirrors, archived trees and tools that depend on proprietary bank, broker or tax-authority services are flagged in the entry text.

## Budgeting and money trackers

Self-hosted and desktop apps for household budgets, envelopes, spending limits and net worth. Maybe is archived; Sure is the community fork. Bank-sync importers often go through third-party providers, which is flagged in those entries.

- [Actual](https://github.com/actualbudget/actual) - A local-first personal finance tool, written in Node.js, with synchronization so changes can move between devices, plus optional Docker or local Windows, macOS and Linux apps. ![Stars](https://img.shields.io/github/stars/actualbudget/actual?style=flat-square&label=%E2%AD%90)
- [Budget Board](https://github.com/teelur/budget-board) - A simple app for tracking monthly spending and working towards financial goals. ![Stars](https://img.shields.io/github/stars/teelur/budget-board?style=flat-square&label=%E2%AD%90)
- [budgetzero](https://github.com/budgetzero/budgetzero) - An open-source, self-hosted, zero-based budgeting system, with OFX, QFX and CSV import. The README still describes it as an alpha version. This snapshot last saw a push on 2022-08-12. ![Stars](https://img.shields.io/github/stars/budgetzero/budgetzero?style=flat-square&label=%E2%AD%90)
- [Econumo](https://github.com/econumo/econumo) - A self-hosted personal finance and budgeting app that ships as a single Go binary in a Docker image, with a web app, SQLite or PostgreSQL, and support for personal and family budgets. ![Stars](https://img.shields.io/github/stars/econumo/econumo?style=flat-square&label=%E2%AD%90)
- [Expensave](https://github.com/algirdasc/expensave) - A personal and family expense-tracking and budgeting application, including a shared calendar and bank-statement import. ![Stars](https://img.shields.io/github/stars/algirdasc/expensave?style=flat-square&label=%E2%AD%90)
- [ezBookkeeping](https://github.com/mayswind/ezbookkeeping) - An open-source, self-hosted personal finance app for recording daily transactions, importing data and analysing spending with charts, including a mobile-friendly PWA interface. ![Stars](https://img.shields.io/github/stars/mayswind/ezbookkeeping?style=flat-square&label=%E2%AD%90)
- [Firefly III](https://github.com/firefly-iii/firefly-iii) - A self-hosted personal finances manager that can track expenses and income, with budgets, categories, tags, a rules engine, recurring transactions, piggy banks and a REST API. ![Stars](https://img.shields.io/github/stars/firefly-iii/firefly-iii?style=flat-square&label=%E2%AD%90)
- [Firefly III Data Importer](https://github.com/firefly-iii/data-importer) - A companion tool, kept as a separate repository for security and maintenance, that imports transactions into Firefly III. The README states that it does not connect to a bank directly and instead uses third-party data providers, some of which charge a fee. ![Stars](https://img.shields.io/github/stars/firefly-iii/data-importer?style=flat-square&label=%E2%AD%90)
- [KMyMoney](https://github.com/KDE/kmymoney) - An open-source personal finance application from the KDE software family, written in C++ and Qt, for Linux, Windows, BSD and macOS. This GitHub repository is an official KDE mirror of invent.kde.org/office/kmymoney. The tree ships GPL-2.0-or-later and GPL-3.0-or-later licence files; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/KDE/kmymoney?style=flat-square&label=%E2%AD%90)
- [Kresus](https://github.com/kresusapp/kresus) - An open-source, self-hosted personal finance manager for tracking banking history, checking an overall balance and tagging spending. ![Stars](https://img.shields.io/github/stars/kresusapp/kresus?style=flat-square&label=%E2%AD%90)
- [Maybe](https://github.com/maybe-finance/maybe) - A self-hostable personal finance app. This repository is archived and its README says it is no longer actively maintained; see the final v0.6.0 release notes. Sure, listed below, is a community fork. Maybe is a trademark of Maybe Finance, Inc. ![Stars](https://img.shields.io/github/stars/maybe-finance/maybe?style=flat-square&label=%E2%AD%90)
- [Money Manager Ex](https://github.com/moneymanagerex/moneymanagerex) - An easy-to-use money management application built with wxWidgets. ![Stars](https://img.shields.io/github/stars/moneymanagerex/moneymanagerex?style=flat-square&label=%E2%AD%90)
- [MyFin Budget](https://github.com/afaneca/myfin) - A personal finances platform, with a web app, a REST API and an Android client, for budgeting, tracking income and spending, and forecasting. ![Stars](https://img.shields.io/github/stars/afaneca/myfin?style=flat-square&label=%E2%AD%90)
- [Ocular](https://github.com/simonwep/ocular) - A simplistic, open-source budgeting app for tracking a budget across months and years. ![Stars](https://img.shields.io/github/stars/simonwep/ocular?style=flat-square&label=%E2%AD%90)
- [OpenBudgeteer](https://github.com/TheAxelander/OpenBudgeteer) - A budgeting app based on the Bucket Budgeting Principle, inspired by YNAB and Buckets, with a .NET core and a Blazor Server front end. ![Stars](https://img.shields.io/github/stars/TheAxelander/OpenBudgeteer?style=flat-square&label=%E2%AD%90)
- [Sure](https://github.com/we-promise/sure) - A community fork of the archived Maybe Finance personal finance app, for self-hosting with Docker. The README states that this fork is based on Maybe Finance but is not affiliated with or endorsed by Maybe Finance, Inc., and that Maybe is a trademark of Maybe Finance, Inc. ![Stars](https://img.shields.io/github/stars/we-promise/sure?style=flat-square&label=%E2%AD%90)
- [WYGIWYH](https://github.com/eitchtee/WYGIWYH) - A self-hosted finance tracker, whose README describes a no-budget, principles-first approach, with multi-currency support, customizable transactions and a dollar-cost averaging tracker. ![Stars](https://img.shields.io/github/stars/eitchtee/WYGIWYH?style=flat-square&label=%E2%AD%90)
- [YAFFA](https://github.com/kantorge/yaffa) - A personal finance web application for tracking money, expenses, budgets and investments, with a focus on long-term financial planning. ![Stars](https://img.shields.io/github/stars/kantorge/yaffa?style=flat-square&label=%E2%AD%90)

## Bookkeeping and plain-text accounting

Double-entry desktop suites and plain-text ledgers, plus web front-ends and helper libraries that sit on top of GnuCash, Ledger or Beancount.

- [Beancount](https://github.com/beancount/beancount) - A double-entry accounting system that uses text files as its ledger. ![Stars](https://img.shields.io/github/stars/beancount/beancount?style=flat-square&label=%E2%AD%90)
- [Beanprice](https://github.com/beancount/beanprice) - A library for fetching daily price quotes for plain-text accounting. ![Stars](https://img.shields.io/github/stars/beancount/beanprice?style=flat-square&label=%E2%AD%90)
- [Beanquery](https://github.com/beancount/beanquery) - A customizable lightweight SQL query tool that works on tabular data, including Beancount. ![Stars](https://img.shields.io/github/stars/beancount/beanquery?style=flat-square&label=%E2%AD%90)
- [Fava](https://github.com/beancount/fava) - A web interface for Beancount. ![Stars](https://img.shields.io/github/stars/beancount/fava?style=flat-square&label=%E2%AD%90)
- [GnuCash](https://github.com/Gnucash/gnucash) - A personal and small-business double-entry accounting application. The licence file is a mixed GNU GPL, mostly GPL-2.0-or-later, with some files under GPL-2.0 and/or GPL-3.0 and an OpenSSL linking exception; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/Gnucash/gnucash?style=flat-square&label=%E2%AD%90)
- [hledger](https://github.com/hledgerorg/hledger) - A robust, fast, intuitive plain-text accounting tool with command-line, terminal and web interfaces. ![Stars](https://img.shields.io/github/stars/hledgerorg/hledger?style=flat-square&label=%E2%AD%90)
- [Ledger](https://github.com/ledger/ledger) - A double-entry accounting system with a command-line reporting interface. The licence file is a BSD-3-Clause text; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/ledger/ledger?style=flat-square&label=%E2%AD%90)
- [Paisa](https://github.com/ananthakumaran/paisa) - A personal finance manager that builds on top of the Ledger double-entry accounting tool, with a web interface for the ledger. ![Stars](https://img.shields.io/github/stars/ananthakumaran/paisa?style=flat-square&label=%E2%AD%90)
- [piecash](https://github.com/sdementen/piecash) - A Pythonic interface to GnuCash SQL documents. The licence file is MIT; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/sdementen/piecash?style=flat-square&label=%E2%AD%90)

## Investment and portfolio trackers

Tools for recording holdings and measuring portfolio performance. These are not brokers and are not investment advice. Crypto trading bots are listed in Awesome Craft Web3 and Awesome Craft Hyperliquid rather than here.

- [Ghostfolio](https://github.com/ghostfolio/ghostfolio) - Open-source wealth management software for keeping track of stocks, ETFs or cryptocurrencies and reviewing portfolio performance. ![Stars](https://img.shields.io/github/stars/ghostfolio/ghostfolio?style=flat-square&label=%E2%AD%90)
- [Portfolio Performance](https://github.com/portfolio-performance/portfolio) - A desktop application for tracking and evaluating the performance of an investment portfolio across stocks, cryptocurrencies and other assets. ![Stars](https://img.shields.io/github/stars/portfolio-performance/portfolio?style=flat-square&label=%E2%AD%90)
- [rotki](https://github.com/rotki/rotki) - An open-source, self-hosted, privacy-focused portfolio manager, accounting and analytics tool. It is often used for crypto holdings; this is not a trading bot. ![Stars](https://img.shields.io/github/stars/rotki/rotki?style=flat-square&label=%E2%AD%90)
- [Wealthfolio](https://github.com/wealthfolio/wealthfolio) - An open-source, private, local-first portfolio tracker for investments, net worth, spending and simulations. The README describes optional paid Wealthfolio Connect brokerage sync; the app itself does not require it. ![Stars](https://img.shields.io/github/stars/wealthfolio/wealthfolio?style=flat-square&label=%E2%AD%90)

## Market data and research

Libraries and research platforms that pull market data. They often depend on proprietary upstream APIs, which are flagged in the entries. They are not household budget apps.

- [OpenBB](https://github.com/openbq-org/OpenBB) - Open Data Platform by OpenBB, an open-source toolset for integrating proprietary, licensed and public data sources into downstream applications such as research dashboards. This repository was previously published as OpenBB-finance/OpenBB and now lives under the openbq-org organisation. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root. This is a research platform, not a household budget app. ![Stars](https://img.shields.io/github/stars/openbq-org/OpenBB?style=flat-square&label=%E2%AD%90)
- [yfinance](https://github.com/ranaroussi/yfinance) - A Python library for downloading market data from Yahoo Finance's API. Yahoo Finance itself is a proprietary service. ![Stars](https://img.shields.io/github/stars/ranaroussi/yfinance?style=flat-square&label=%E2%AD%90)

## Mortgage, housing and rental management

Open-source calculators that can model a loan or a buy-versus-rent path, and self-hosted tools for small landlords. Calculator results are educational models, not advice. Source-available licences are flagged.

- [MicroRealEstate](https://github.com/microrealestate/microrealestate) - A self-hosted property management application for landlords, for recording rent payments, generating leases from templates and emailing receipts. The current tree is licensed under the Sustainable Use License v2.0, which is not OSI-approved; commits up to 479d0ad on 9 December 2025 remain under MIT. Commercial use and managing more than five rental units require a separate licence. ![Stars](https://img.shields.io/github/stars/microrealestate/microrealestate?style=flat-square&label=%E2%AD%90)
- [OpenProperty](https://github.com/clawnify/OpenProperty) - Self-hosted rental property management with units, tenants, leases, a rent ledger that can be matched from a bank statement, late-rent reminders and maintenance work orders. The README states that it does not take card or bank payments itself. ![Stars](https://img.shields.io/github/stars/clawnify/OpenProperty?style=flat-square&label=%E2%AD%90)
- [Personal Finance Calculators](https://github.com/binarycodes/calculators) - Self-hostable personal-finance calculators, including retirement, loan and buy-versus-rent tools, that run in the browser so the numbers never leave the device. ![Stars](https://img.shields.io/github/stars/binarycodes/calculators?style=flat-square&label=%E2%AD%90)

## Shared expenses

Tools for splitting bills with a household, a family or a travelling group.

- [Cospend](https://github.com/julien-nc/cospend-nc) - A Nextcloud group and shared-budget manager, inspired by IHateMoney, for creating projects with members and bills and computing balances and a settlement plan. ![Stars](https://img.shields.io/github/stars/julien-nc/cospend-nc?style=flat-square&label=%E2%AD%90)
- [Family Accounting Tool](https://github.com/nymanjens/facto) - A web-based finance manager that keeps track of every transaction a family makes, including internal debt between members and checks for unexpected expenses. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/nymanjens/facto?style=flat-square&label=%E2%AD%90)
- [IHateMoney](https://github.com/spiral-project/ihatemoney) - A web application for shared budget management that keeps track of who bought what, when and for whom, and helps settle the bills. The licence file is a BSD-3-Clause text with an additional informal beer-for-the-authors note; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/spiral-project/ihatemoney?style=flat-square&label=%E2%AD%90)
- [PixelNoteStudio Free Calculators](https://github.com/pixelnotestudio/seller-delivery-calculators) - Open-source (MIT) single-file browser calculators for couples and households, including a 2027 shared-bill split and settlement calculator (50:50 or income-ratio split, date budget and joint savings goal) that runs locally without an account. ![Stars](https://img.shields.io/github/stars/pixelnotestudio/seller-delivery-calculators?style=flat-square&label=%E2%AD%90)
- [Spliit](https://github.com/spliit-app/spliit) - A free and open-source alternative to Splitwise for sharing expenses with friends and family, including group balances, uneven splits and receipt scanning. ![Stars](https://img.shields.io/github/stars/spliit-app/spliit?style=flat-square&label=%E2%AD%90)

## Subscriptions, receipts and coupons

Trackers for recurring payments, stored receipts and gift cards or vouchers.

- [Receipt Wrangler](https://github.com/Receipt-Wrangler/receipt-wrangler) - A receipt manager whose API, desktop and mobile apps now live in one repository, for creating and categorising receipts. The licence files in api/ and desktop/ are AGPL-3.0; GitHub reports no standard SPDX identifier at the repository root. ![Stars](https://img.shields.io/github/stars/Receipt-Wrangler/receipt-wrangler?style=flat-square&label=%E2%AD%90)
- [VoucherVault](https://github.com/l4rm4nd/VoucherVault) - A Django web application to store and manage vouchers, coupons, loyalty and gift cards digitally, with expiry notifications, a PWA and OIDC SSO. ![Stars](https://img.shields.io/github/stars/l4rm4nd/VoucherVault?style=flat-square&label=%E2%AD%90)
- [Wallos](https://github.com/ellite/wallos) - An open-source, self-hostable personal subscription tracker for visualising recurring expenses. ![Stars](https://img.shields.io/github/stars/ellite/wallos?style=flat-square&label=%E2%AD%90)

## Tax filing

Open-source personal tax-filing software. Official tax-authority sites are references, not entries. UsTaxes covers US federal returns with limited state support. Malaysian e-invoice and LHDN tools are listed in Awesome Craft Malaysia.

- [UsTaxes](https://github.com/ustaxes/UsTaxes) - A free, open-source, client-side tax filing application for the US Federal 1040 form, available as a web and desktop app, with data stored locally. State support is limited; see the README for the tax years and forms that are implemented. This is not official IRS software and is not tax advice. Malaysian e-invoice and tax-authority tools are listed in Awesome Craft Malaysia. ![Stars](https://img.shields.io/github/stars/ustaxes/UsTaxes?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-PersonalFinance&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-PersonalFinance&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
