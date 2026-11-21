#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-21"
ACTIVE_SINCE = "2026-10-22"

RELATED_ALL = [
    ('Awesome Craft', 'Awesome-Craft', 'A curated list of open-source, self-hostable alternatives to popular SaaS tools.'),
    ('Awesome Craft 3DPrinting', 'Awesome-Craft-3DPrinting', 'A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.'),
    ('Awesome Craft Agents', 'Awesome-Craft-Agents', 'A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.'),
    ('Awesome Craft AI', 'Awesome-Craft-AI', 'A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.'),
    ('Awesome Craft AWS', 'Awesome-Craft-AWS', 'A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.'),
    ('Awesome Craft Azure', 'Awesome-Craft-Azure', 'A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.'),
    ('Awesome Craft BSC', 'Awesome-Craft-BSC', 'A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.'),
    ('Awesome Craft CodeGen', 'Awesome-Craft-CodeGen', 'A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.'),
    ('Awesome Craft Copilot', 'Awesome-Craft-Copilot', 'A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.'),
    ('Awesome Craft Creative', 'Awesome-Craft-Creative', 'A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.'),
    ('Awesome Craft CUDA', 'Awesome-Craft-CUDA', 'A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.'),
    ('Awesome Craft Cybersecurity', 'Awesome-Craft-Cybersecurity', 'A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.'),
    ('Awesome Craft DeepSeek', 'Awesome-Craft-DeepSeek', 'A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.'),
    ('Awesome Craft DesignSystem', 'Awesome-Craft-DesignSystem', 'A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.'),
    ('Awesome Craft DevOps', 'Awesome-Craft-DevOps', 'A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.'),
    ('Awesome Craft DNA', 'Awesome-Craft-DNA', 'A curated list of open-source tools for DNA, genomics and synthetic biology.'),
    ('Awesome Craft Dynamics365', 'Awesome-Craft-Dynamics365', 'A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.'),
    ('Awesome Craft Ethereum', 'Awesome-Craft-Ethereum', 'A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.'),
    ('Awesome Craft EV', 'Awesome-Craft-EV', 'A curated list of open-source software and hardware for electric vehicles and charging.'),
    ('Awesome Craft GCP', 'Awesome-Craft-GCP', 'A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.'),
    ('Awesome Craft Gemini', 'Awesome-Craft-Gemini', 'A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.'),
    ('Awesome Craft GitHub', 'Awesome-Craft-GitHub', 'A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.'),
    ('Awesome Craft GTA6', 'Awesome-Craft-GTA6', 'A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.'),
    ('Awesome Craft Hardware', 'Awesome-Craft-Hardware', 'A curated list of open-source tools for PCB, FPGA, ASIC and chip design.'),
    ('Awesome Craft Hyperliquid', 'Awesome-Craft-Hyperliquid', 'A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.'),
    ('Awesome Craft ImageGen', 'Awesome-Craft-ImageGen', 'A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.'),
    ('Awesome Craft Jarvis', 'Awesome-Craft-Jarvis', 'A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.'),
    ('Awesome Craft macOS', 'Awesome-Craft-macOS', 'A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.'),
    ('Awesome Craft Malaysia', 'Awesome-Craft-Malaysia', 'A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.'),
    ('Awesome Craft Mars', 'Awesome-Craft-Mars', 'A curated list of open-source tools and open data for Mars missions and settlement planning.'),
    ('Awesome Craft Microsoft365', 'Awesome-Craft-Microsoft365', 'A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLI, PnP tooling, Teams and SharePoint development, identity and Exchange utilities, and community samples.'),
    ('Awesome Craft Neuro', 'Awesome-Craft-Neuro', 'A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.'),
    ('Awesome Craft Robotics', 'Awesome-Craft-Robotics', 'A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.'),
    ('Awesome Craft Salesforce', 'Awesome-Craft-Salesforce', 'A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.'),
    ('Awesome Craft SAP', 'Awesome-Craft-SAP', 'A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.'),
    ('Awesome Craft SecondBrain', 'Awesome-Craft-SecondBrain', 'A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.'),
    ('Awesome Craft Solana', 'Awesome-Craft-Solana', 'A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.'),
    ('Awesome Craft Space', 'Awesome-Craft-Space', 'A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.'),
    ('Awesome Craft Starlink', 'Awesome-Craft-Starlink', 'A curated list of open-source tools for Starlink and other LEO satellite internet systems.'),
    ('Awesome Craft Steam', 'Awesome-Craft-Steam', 'A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.'),
    ('Awesome Craft Video', 'Awesome-Craft-Video', 'A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.'),
    ('Awesome Craft VideoGen', 'Awesome-Craft-VideoGen', 'A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.'),
    ('Awesome Craft Web3', 'Awesome-Craft-Web3', 'A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.'),
]


TITLE = "Awesome Craft PersonalFinance"
SLUG = "Awesome-Craft-PersonalFinance"
TAGLINE = "A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management."
SVG = "craft-personalfinance.svg"
SVG_ALT = "Pixel-art evening workshop with a small house model, an open ledger and coin stacks on a wooden workbench, labelled CRAFT FINANCE"
LEAD = (
    "This list covers open-source tools for tracking a household budget, keeping a ledger, "
    "comparing a mortgage with rent, filing a personal tax return, splitting shared bills and "
    "managing a small rental. It is not investment, tax or legal advice, and a calculator that "
    "models a thirty-year buy-versus-rent path is only a model. Descriptions come from each "
    "project's own README. Bank connections in several apps go through third-party providers; "
    "check those terms before you connect an account. Business invoicing, ERP and Malaysian "
    "e-invoice tools are listed in Awesome Craft and Awesome Craft Malaysia rather than repeated "
    "here. Automated trading and leverage bots belong in Awesome Craft Web3 and Awesome Craft "
    "Hyperliquid. Every GitHub entry below was checked on 2026-11-21."
)

LICENCE_NOTE = (
    "Read each project licence before you use it. Mixed-licence repositories, non-OSI licences, "
    "source-available or open-core projects, official mirrors, archived trees and tools that "
    "depend on proprietary bank, broker or tax-authority services are flagged in the entry text."
)

C = [
    (
        "Budgeting and money trackers",
        None,
        [
            (
                "Actual",
                "actualbudget/actual",
                "A local-first personal finance tool, written in Node.js, with synchronization so changes can move between devices, plus optional Docker or local Windows, macOS and Linux apps",
            ),
            (
                "Budget Board",
                "teelur/budget-board",
                "A simple app for tracking monthly spending and working towards financial goals",
            ),
            (
                "budgetzero",
                "budgetzero/budgetzero",
                "An open-source, self-hosted, zero-based budgeting system, with OFX, QFX and CSV import. The README still describes it as an alpha version. This snapshot last saw a push on 2022-08-12",
            ),
            (
                "Econumo",
                "econumo/econumo",
                "A self-hosted personal finance and budgeting app that ships as a single Go binary in a Docker image, with a web app, SQLite or PostgreSQL, and support for personal and family budgets",
            ),
            (
                "Expensave",
                "algirdasc/expensave",
                "A personal and family expense-tracking and budgeting application, including a shared calendar and bank-statement import",
            ),
            (
                "ezBookkeeping",
                "mayswind/ezbookkeeping",
                "An open-source, self-hosted personal finance app for recording daily transactions, importing data and analysing spending with charts, including a mobile-friendly PWA interface",
            ),
            (
                "Firefly III",
                "firefly-iii/firefly-iii",
                "A self-hosted personal finances manager that can track expenses and income, with budgets, categories, tags, a rules engine, recurring transactions, piggy banks and a REST API",
            ),
            (
                "Firefly III Data Importer",
                "firefly-iii/data-importer",
                "A companion tool, kept as a separate repository for security and maintenance, that imports transactions into Firefly III. The README states that it does not connect to a bank directly and instead uses third-party data providers, some of which charge a fee",
            ),
            (
                "KMyMoney",
                "KDE/kmymoney",
                "An open-source personal finance application from the KDE software family, written in C++ and Qt, for Linux, Windows, BSD and macOS. This GitHub repository is an official KDE mirror of invent.kde.org/office/kmymoney. The tree ships GPL-2.0-or-later and GPL-3.0-or-later licence files; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "Kresus",
                "kresusapp/kresus",
                "An open-source, self-hosted personal finance manager for tracking banking history, checking an overall balance and tagging spending",
            ),
            (
                "Maybe",
                "maybe-finance/maybe",
                "A self-hostable personal finance app. This repository is archived and its README says it is no longer actively maintained; see the final v0.6.0 release notes. Sure, listed below, is a community fork. Maybe is a trademark of Maybe Finance, Inc.",
            ),
            (
                "Money Manager Ex",
                "moneymanagerex/moneymanagerex",
                "An easy-to-use money management application built with wxWidgets",
            ),
            (
                "MyFin Budget",
                "afaneca/myfin",
                "A personal finances platform, with a web app, a REST API and an Android client, for budgeting, tracking income and spending, and forecasting",
            ),
            (
                "Ocular",
                "simonwep/ocular",
                "A simplistic, open-source budgeting app for tracking a budget across months and years",
            ),
            (
                "OpenBudgeteer",
                "TheAxelander/OpenBudgeteer",
                "A budgeting app based on the Bucket Budgeting Principle, inspired by YNAB and Buckets, with a .NET core and a Blazor Server front end",
            ),
            (
                "Sure",
                "we-promise/sure",
                "A community fork of the archived Maybe Finance personal finance app, for self-hosting with Docker. The README states that this fork is based on Maybe Finance but is not affiliated with or endorsed by Maybe Finance, Inc., and that Maybe is a trademark of Maybe Finance, Inc.",
            ),
            (
                "WYGIWYH",
                "eitchtee/WYGIWYH",
                "A self-hosted finance tracker, whose README describes a no-budget, principles-first approach, with multi-currency support, customizable transactions and a dollar-cost averaging tracker",
            ),
            (
                "YAFFA",
                "kantorge/yaffa",
                "A personal finance web application for tracking money, expenses, budgets and investments, with a focus on long-term financial planning",
            ),
        ],
    ),
    (
        "Bookkeeping and plain-text accounting",
        None,
        [
            (
                "Beancount",
                "beancount/beancount",
                "A double-entry accounting system that uses text files as its ledger",
            ),
            (
                "Beanprice",
                "beancount/beanprice",
                "A library for fetching daily price quotes for plain-text accounting",
            ),
            (
                "Beanquery",
                "beancount/beanquery",
                "A customizable lightweight SQL query tool that works on tabular data, including Beancount",
            ),
            (
                "Fava",
                "beancount/fava",
                "A web interface for Beancount",
            ),
            (
                "GnuCash",
                "Gnucash/gnucash",
                "A personal and small-business double-entry accounting application. The licence file is a mixed GNU GPL, mostly GPL-2.0-or-later, with some files under GPL-2.0 and/or GPL-3.0 and an OpenSSL linking exception; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "hledger",
                "hledgerorg/hledger",
                "A robust, fast, intuitive plain-text accounting tool with command-line, terminal and web interfaces",
            ),
            (
                "Ledger",
                "ledger/ledger",
                "A double-entry accounting system with a command-line reporting interface. The licence file is a BSD-3-Clause text; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "Paisa",
                "ananthakumaran/paisa",
                "A personal finance manager that builds on top of the Ledger double-entry accounting tool, with a web interface for the ledger",
            ),
            (
                "piecash",
                "sdementen/piecash",
                "A Pythonic interface to GnuCash SQL documents. The licence file is MIT; GitHub reports no standard SPDX identifier at the repository root",
            ),
        ],
    ),
    (
        "Investment and portfolio trackers",
        None,
        [
            (
                "Ghostfolio",
                "ghostfolio/ghostfolio",
                "Open-source wealth management software for keeping track of stocks, ETFs or cryptocurrencies and reviewing portfolio performance",
            ),
            (
                "Portfolio Performance",
                "portfolio-performance/portfolio",
                "A desktop application for tracking and evaluating the performance of an investment portfolio across stocks, cryptocurrencies and other assets",
            ),
            (
                "rotki",
                "rotki/rotki",
                "An open-source, self-hosted, privacy-focused portfolio manager, accounting and analytics tool. It is often used for crypto holdings; this is not a trading bot",
            ),
            (
                "Wealthfolio",
                "wealthfolio/wealthfolio",
                "An open-source, private, local-first portfolio tracker for investments, net worth, spending and simulations. The README describes optional paid Wealthfolio Connect brokerage sync; the app itself does not require it",
            ),
        ],
    ),
    (
        "Market data and research",
        None,
        [
            (
                "OpenBB",
                "openbq-org/OpenBB",
                "Open Data Platform by OpenBB, an open-source toolset for integrating proprietary, licensed and public data sources into downstream applications such as research dashboards. This repository was previously published as OpenBB-finance/OpenBB and now lives under the openbq-org organisation. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root. This is a research platform, not a household budget app",
            ),
            (
                "yfinance",
                "ranaroussi/yfinance",
                "A Python library for downloading market data from Yahoo Finance's API. Yahoo Finance itself is a proprietary service",
            ),
        ],
    ),
    (
        "Mortgage, housing and rental management",
        None,
        [
            (
                "MicroRealEstate",
                "microrealestate/microrealestate",
                "A self-hosted property management application for landlords, for recording rent payments, generating leases from templates and emailing receipts. The current tree is licensed under the Sustainable Use License v2.0, which is not OSI-approved; commits up to 479d0ad on 9 December 2025 remain under MIT. Commercial use and managing more than five rental units require a separate licence",
            ),
            (
                "OpenProperty",
                "clawnify/OpenProperty",
                "Self-hosted rental property management with units, tenants, leases, a rent ledger that can be matched from a bank statement, late-rent reminders and maintenance work orders. The README states that it does not take card or bank payments itself",
            ),
            (
                "Personal Finance Calculators",
                "binarycodes/calculators",
                "Self-hostable personal-finance calculators, including retirement, loan and buy-versus-rent tools, that run in the browser so the numbers never leave the device",
            ),
        ],
    ),
    (
        "Shared expenses",
        None,
        [
            (
                "Cospend",
                "julien-nc/cospend-nc",
                "A Nextcloud group and shared-budget manager, inspired by IHateMoney, for creating projects with members and bills and computing balances and a settlement plan",
            ),
            (
                "Family Accounting Tool",
                "nymanjens/facto",
                "A web-based finance manager that keeps track of every transaction a family makes, including internal debt between members and checks for unexpected expenses. The licence file is Apache-2.0; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "IHateMoney",
                "spiral-project/ihatemoney",
                "A web application for shared budget management that keeps track of who bought what, when and for whom, and helps settle the bills. The licence file is a BSD-3-Clause text with an additional informal beer-for-the-authors note; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "Spliit",
                "spliit-app/spliit",
                "A free and open-source alternative to Splitwise for sharing expenses with friends and family, including group balances, uneven splits and receipt scanning",
            ),
        ],
    ),
    (
        "Subscriptions, receipts and coupons",
        None,
        [
            (
                "Receipt Wrangler",
                "Receipt-Wrangler/receipt-wrangler",
                "A receipt manager whose API, desktop and mobile apps now live in one repository, for creating and categorising receipts. The licence files in api/ and desktop/ are AGPL-3.0; GitHub reports no standard SPDX identifier at the repository root",
            ),
            (
                "VoucherVault",
                "l4rm4nd/VoucherVault",
                "A Django web application to store and manage vouchers, coupons, loyalty and gift cards digitally, with expiry notifications, a PWA and OIDC SSO",
            ),
            (
                "Wallos",
                "ellite/wallos",
                "An open-source, self-hostable personal subscription tracker for visualising recurring expenses",
            ),
        ],
    ),
    (
        "Tax filing",
        None,
        [
            (
                "UsTaxes",
                "ustaxes/UsTaxes",
                "A free, open-source, client-side tax filing application for the US Federal 1040 form, available as a web and desktop app, with data stored locally. State support is limited; see the README for the tax years and forms that are implemented. This is not official IRS software and is not tax advice. Malaysian e-invoice and tax-authority tools are listed in Awesome Craft Malaysia",
            ),
        ],
    ),
]

INTRO = {
    "Budgeting and money trackers": "Self-hosted and desktop apps for household budgets, envelopes, spending limits and net worth. Maybe is archived; Sure is the community fork. Bank-sync importers often go through third-party providers, which is flagged in those entries.",
    "Bookkeeping and plain-text accounting": "Double-entry desktop suites and plain-text ledgers, plus web front-ends and helper libraries that sit on top of GnuCash, Ledger or Beancount.",
    "Investment and portfolio trackers": "Tools for recording holdings and measuring portfolio performance. These are not brokers and are not investment advice. Crypto trading bots are listed in Awesome Craft Web3 and Awesome Craft Hyperliquid rather than here.",
    "Market data and research": "Libraries and research platforms that pull market data. They often depend on proprietary upstream APIs, which are flagged in the entries. They are not household budget apps.",
    "Mortgage, housing and rental management": "Open-source calculators that can model a loan or a buy-versus-rent path, and self-hosted tools for small landlords. Calculator results are educational models, not advice. Source-available licences are flagged.",
    "Shared expenses": "Tools for splitting bills with a household, a family or a travelling group.",
    "Subscriptions, receipts and coupons": "Trackers for recurring payments, stored receipts and gift cards or vouchers.",
    "Tax filing": "Open-source personal tax-filing software. Official tax-authority sites are references, not entries. UsTaxes covers US federal returns with limited state support. Malaysian e-invoice and LHDN tools are listed in Awesome Craft Malaysia.",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]
o.append("\n## Dashboard\n")
o.append(
    f"""<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)
top = sorted(starred, key=lambda t: -S[t[1]]["stars"])[:10]
mx = S[top[0][1]]["stars"]
o.append(
    '### 🏆 Leaderboard\n\nStar counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n\n<table>\n<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>'
)
for i, t in enumerate(top, 1):
    s = S[t[1]]["stars"]
    bar = "█" * max(1, round(s / mx * 20))
    medal = ["🥇", "🥈", "🥉"][i - 1] if i < 4 else i
    o.append(
        f'<tr><td align="center">{medal}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td><td align="right">{fact(k(s))}</td><td><code>{bar}</code></td></tr>'
    )
o.append("</table>\n")
o.append("\n### Stars by category\n")
o.append(
    "These category totals are ESTIMATE sums of the per-repository FACT star counts.\n\n```mermaid\npie showData\n    title Combined GitHub stars by category"
)
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts if S[t[1]]["stars"] is not None]
    o.append(f'    "{n}" : {sum(S[t[1]]["stars"] for t in sub)}')
o.append("```\n")
lc = {}
for t in tools:
    L = LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"])
    lc[L] = lc.get(L, 0) + 1
o.append(
    "### Licences\n\n"
    + " ".join(
        f"![{L}](https://img.shields.io/badge/{U.quote(str(L).replace('-', '--'))}-{c}-64748b?style=flat-square)"
        for L, c in sorted(lc.items(), key=lambda x: -x[1])
    )
    + "\n\nThese badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "
    + '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    + "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n] + "\n")
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
