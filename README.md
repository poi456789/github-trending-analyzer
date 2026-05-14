# GitHub Trending Analyzer

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A production-ready tool that **discovers high-value open-source projects** from GitHub Trending, **analyzes their real-world applications**, and **generates multi-platform promotional content** for content marketing teams, AI product analysts, and indie developers.

## Why This Tool?

GitHub Trending generates hundreds of projects daily, but most are low-level frameworks or pure research. This tool is purpose-built **for commercialization teams** — it filters, ranks, and deconstructs only those projects that solve concrete business problems, then outputs ready-to-use marketing copy in the format of each platform.

## Key Features

- **Automatic data fetching** — scrapes GitHub Trending with zero external dependencies (pure Python standard library). Falls back gracefully if primary method fails.
- **Smart project filtering** — automatically excludes pure research, infrastructure frameworks; prioritizes AI productivity tools, automation scripts, and data processing utilities.
- **Deep pain-point analysis** — maps each project to specific industries, job roles, and use cases, with methodology-driven walkthroughs rather than feature lists.
- **Multi-platform content generation** — produces formatted copy tailored for Xiaohongshu, Douyin (TikTok China), WeChat Official Accounts, and Xianyu, including payment guidance for WeChat/Alipay/MetaMask.
- **Self-healing pipeline** — detects dependency failures and attempts auto-installation before falling back; requires no manual intervention.

## Quick Start

### Requirements

- Python 3.8+
- No external dependencies required for fallback mode (recommended for production)

### Installation

```bash
git clone https://github.com/poi456789/github-trending-analyzer.git
cd github-trending-analyzer
```

### Usage

```bash
# Fetch daily trending data
python3 run.py daily

# Fetch weekly trending data
python3 run.py weekly

# Fetch monthly trending data
python3 run.py monthly
```

The output is a JSON array of parsed trending projects with repository names, descriptions, and URLs.

## Project Structure

```
github-trending-analyzer/
├── run.py                          # Entry point with auto-healing launcher
├── SKILL.md                        # Skill configuration and execution logic
├── README.md
├── scripts/
│   ├── fetch_trending.py           # Primary scraper (requests + BeautifulSoup)
│   └── fetch_trending_fallback.py  # Zero-dependency fallback scraper
├── references/
│   └── PROMPT_DESIGN.md            # Analysis framework & promotional copy templates
└── assets/
    └── output_template.md          # Output format templates for all platforms
```

## How It Works

### Phase 1: Data Fetching with Self-Healing

The launcher (`run.py`) attempts the primary scraper first. If it fails due to missing dependencies, it automatically installs them, retries, and falls back to the pure standard library scraper if all else fails — **zero manual intervention required**.

### Phase 2: Smart Filtering & Deep Decomposition (First Output)

Projects are filtered against business value criteria:
- Exclude: infrastructure frameworks, pure research, long-term evergreen projects
- Retain: AI tools, automation scripts, data processing utilities with **complete product forms**

Each selected project is then decomposed into:
- Target industry & job roles
- High-frequency pain points & use cases
- Step-by-step methodology for tool integration
- Technical breakthrough significance (if applicable)

### Phase 3: Multi-Platform Content Generation (On Demand)

Only executed after user confirmation. Generates formatted promotional copy for:
- **Xiaohongshu** (RED): detailed tutorials with actionable steps
- **Douyin** (TikTok China): short, punchy scripts highlighting before/after contrast
- **WeChat Official Accounts**: in-depth business solution whitepapers
- **Xianyu** (used-goods platform): direct conversion copy for deployment services

## Customization

To customize the analysis criteria or output style, edit:

- `references/PROMPT_DESIGN.md` — Adjust analysis dimensions and copywriting templates
- `assets/output_template.md` — Modify output formatting for each platform

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details. Feel free to use, modify, and distribute for commercial or personal projects.

## Disclaimer

This tool is intended for **legal and ethical content marketing purposes only**. Users are responsible for ensuring their use complies with applicable laws, platform terms of service, and intellectual property rights. The maintainers assume no liability for misuse.
