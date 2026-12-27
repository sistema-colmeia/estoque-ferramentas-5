# RMBC Copywriting Skills — Direct Response Agent Skills for Claude, OpenAI & Cursor

[![42 Agent Skills](https://img.shields.io/badge/Skills-42%20RMBC%20Skills-22c55e?style=flat-square)](https://github.com/coleschaffer/copywritingskills-rmbc)
[![Platforms](https://img.shields.io/badge/Works%20With-Claude%20%7C%20OpenAI%20%7C%20Cursor%20%7C%20Windsurf-black?style=flat-square&logo=anthropic)](https://github.com/coleschaffer/copywritingskills-rmbc)
[![Blind A/B Validated](https://img.shields.io/badge/Blind%20A%2FB%20Preference-83%25%20(%2B17pp)-38bdf8?style=flat-square)](#how-skills-work-together)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)

> **Stefan Georgi's $700M+ RMBC direct-response copywriting methodology packaged as modular Agent Skills for Claude Code, Claude Desktop, OpenAI, Cursor, Windsurf, and any Agent Skills-compatible host.**

---

## What Are RMBC Skills?

**RMBC** stands for **Research, Mechanism, Brief, Copy** — the four phases of Stefan Georgi's proven direct-response framework. Instead of generic *"write me an ad"* prompts, RMBC Skills give AI coding and writing agents the same structured methodology Stefan uses: clinical ingredient research, unique mechanism differentiation, archetype-backed hook batteries, and copy audits scored against direct-response fundamentals.

```mermaid
flowchart LR
    CTX["rmbc-context<br/>(Foundational Hub)"] --> R["Research<br/>ingredient-research<br/>unified-research-synthesizer"]
    R --> M["Mechanism<br/>mechanism-ideation<br/>ad-angle-generator"]
    M --> B["Brief<br/>creative-brief<br/>funnel-architecture"]
    B --> C["Copy (27 Skills)<br/>vsl-script · fb-ad-copy<br/>lander-copy · email-promo"]
    C --> G["5 Automated Quality Gates<br/>83% Blind A/B Preference (+17pp)"]
```

---

## How Skills Work Together

**`rmbc-context`** loads automatically as the foundational hub, providing every other skill with RMBC terminology, structure, and persuasion standards.

Every copy-generation skill enforces **5 blind-tested quality gates** (**+17pp** improvement over ungated output, **83% blind human preference**):

- **Specificity gate** — every claim must include a number, name, or timeframe
- **Mechanism quantification** — mechanism references must cite a specific data point
- **Audience journey** — copy must reference where the reader is (what they've tried and what failed)
- **Proof diversity** — 2+ proof types required (testimonial, statistical, authority, case study)
- **Objection handling** — 2+ objections addressed with concrete responses

---

## Quick Start & Installation Walkthrough

Choose whichever installation method fits your workflow:

### Option 1: CLI Install *(Recommended)*

```bash
npx skills add stefan-georgi/copywritingskills-rmbc
```

### Option 2: Clone & Copy (Claude Code / Local Skills)

```bash
git clone https://github.com/stefan-georgi/copywritingskills-rmbc.git
cp -r copywritingskills-rmbc/skills/* ~/.claude/skills/
```

### Option 3: Claude Code Plugin / SkillKit / Git Submodule

```bash
# Claude Code Plugin
claude install rmbc-skills

# SkillKit
npx skillkit install stefan-georgi/copywritingskills-rmbc

# Git Submodule (for team repos)
git submodule add https://github.com/stefan-georgi/copywritingskills-rmbc.git rmbc-ref
cp -r rmbc-ref/skills/* ~/.claude/skills/
```

### Option 4: OpenAI / Cursor / Windsurf / Fork & Customize
- See the `openai/` directory for OpenAI-formatted instructions and `examples/` for sample runs.
- Fork this repository to customize skills for your brand, compliance rules, or vertical.

---

## Usage Examples

RMBC Skills respond to natural language — just tell your agent what you need:

- **"Audit this ad copy"** → runs `rmbc-copy-audit` — scores your copy against DR fundamentals and returns prioritized fixes
- **"Generate hooks for my supplement"** → runs `hook-battery` — produces 10 hooks across 5 psychological triggers
- **"Research CoQ10 ingredients"** → runs `ingredient-research` — pulls clinical studies, dosages, and compliant claims
- **"Create a unique mechanism for this fat burner"** → runs `mechanism-ideation` — builds differentiated mechanism angles
- **"Write PDP copy for this product"** → runs `pdp-ecomm-template` — writes conversion-focused e-commerce PDP copy

---

## Available Skills (42)

### Benchmark-Tested Flagships (3 skills)

| Skill | What It Does | Tested Niches | Improved vs Original |
|-------|-------------|---------------|---------------------|
| `hook-battery` | Generates 10 hooks across 5 psychological trigger types | Berberine supplement, Creatine fitness | 100% vs 100% (both strong) |
| `email-promo` | Promotional email with A/B subject lines, objection handling, ROI math | Copywriting course, Budgeting app | **88% vs 50% (+38pp)** |
| `copy-rewrite` | Audits then rewrites underperforming copy section-by-section | Berberine email, SaaS landing page | **88% vs 75% (+13pp)** |

### Copy Generation — Full Quality Gates (24 skills)

| Skill | What It Does |
|-------|-------------|
| `advertorial-writer` | Long-form advertorial copy (editorial-style ads) |
| `bonus-stack` | Bonus stack copy that increases perceived offer value |
| `broadcast-email` | Non-promotional broadcast emails (newsletters, updates) |
| `cart-abandonment-flow` | Multi-email cart recovery sequences |
| `checkout-abandonment` | Checkout abandonment recovery copy |
| `email-retention-sequences` | Post-purchase retention email sequences |
| `fb-ad-copy` | Facebook/Meta ad copy (primary text, headlines, descriptions) |
| `guarantee-writer` | Risk-reversal guarantee copy |
| `lander-copy` | Full landing page copy (hero, body, CTA, FAQ) |
| `lead-writer` | Lead magnet and lead generation copy |
| `offer-stack` | Offer stack construction with price anchoring |
| `order-form-cro` | Order form copy optimized for conversion |
| `pdp-ecomm-template` | Product detail page copy for e-commerce |
| `post-purchase-sequence` | Post-purchase onboarding and upsell sequences |
| `reengagement-sequence` | Win-back sequences for lapsed customers |
| `scarcity-urgency` | Scarcity and urgency copy elements |
| `soap-opera-sequence` | Story-driven email sequences (Andre Chaperon style) |
| `thank-you-page` | Thank-you / confirmation page copy with next-step CTA |
| `ugc-brief` | UGC creator briefs for testimonial-style content |
| `upsell-script` | Post-purchase upsell page scripts |
| `upsell-sequence-writer` | Multi-touch upsell email sequences |
| `vsl-script` | Video sales letter scripts (long-form) |
| `webinar-registration-copy` | Webinar registration page copy |
| `welcome-sequence` | Welcome/onboarding email sequences |

### Strategy & Planning — Partial Gates (11 skills)

| Skill | What It Does |
|-------|-------------|
| `ab-test-plan` | A/B test planning with hypothesis, variants, and success criteria |
| `ad-angle-generator` | Generates advertising angles and creative directions |
| `ad-creative-audit` | Audits ad creative against DR performance criteria |
| `competitor-offer-analysis` | Analyzes competitor offers, positioning, and pricing |
| `creative-brief` | Creates creative briefs for copy and design teams |
| `free-offer-brief` | Structures free offer / lead magnet strategy |
| `funnel-architecture` | Maps full funnel architecture (traffic → conversion → retention) |
| `funnel-audit` | Audits existing funnels for conversion leaks |
| `mechanism-ideation` | Creates unique mechanism angles for product differentiation |
| `media-buying-brief` | Briefs for media buyers (targeting, budget, creative specs) |
| `pricing-strategy` | Pricing strategy with anchoring, tiers, and positioning |

### Foundation & Research (4 skills)

| Skill | What It Does | Why No Gates |
|-------|-------------|-------------|
| `rmbc-context` | Loads RMBC methodology and terminology into agent context | Framework definition — consumed by other skills |
| `rmbc-copy-audit` | Scores and critiques copy against DR fundamentals | Auditing rubric — evaluates, doesn't generate |
| `ingredient-research` | Deep-dives ingredients with clinical studies and claims | Raw research output — no persuasion layer |
| `unified-research-synthesizer` | Synthesizes multi-source research into actionable briefs | Research synthesis — feeds into copy skills |

---

## About Stefan Georgi & Copy Accelerator Pro

Stefan Georgi has generated **$700M+ in attributed direct-response results** and runs **Copy Accelerator Pro**, an elite mastermind for copywriters and media buyers. Learn more at [copyaccelerator.com/join](https://copyaccelerator.com/join).

## Contributing & License

- See [CONTRIBUTING.md](CONTRIBUTING.md) to submit new skills, fixes, or benchmarks.
- Licensed under [MIT](LICENSE).
