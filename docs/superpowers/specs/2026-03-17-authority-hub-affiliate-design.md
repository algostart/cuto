# Authority Hub + Scale Machine -- Affiliate Marketing Design

**Date:** 2026-03-17
**Status:** Approved
**Approach:** C -- Authority Hub + Scale Machine

---

## Context

### User Profile
- **Experience:** Complete beginner in affiliate marketing, no existing blog/website/channels
- **Skills:** Content writing, web development, social media, SEO, coding (full stack)
- **Time:** 15+ hours/week, all-in
- **Market:** International (English content, global audience)
- **Goal:** $2000+/month by month 4, with $500-1000 in month 3 from early conversions. Recurring revenue compounds over time.

### Project
Affitor affiliate-skills: 32 AI-powered skills spanning 8 funnel stages. API key configured (`AFFITOR_API_KEY` in `.env`) with unlimited access to `list.affitor.com/api/v1`. Skills consume program data using fields: `reward_value`, `reward_type`, `cookie_days`, `stars_count` (not `commission_rate` or `cookie_duration`).

### Prerequisites
- GitHub account (for GitHub Pages deployment)
- Optional: ad platform accounts (Meta Ads, Google Ads, TikTok Ads) and budget ($50-200/month) for Layer 4 paid ads. If no budget, skip `paid-ad-copy-writer` and focus on organic channels.
- Bun runtime installed (for `affiliate-check` CLI, optional)

### Glossary
- **EPC** -- Earnings Per Click. Total commissions / total clicks. Key metric for comparing programs.
- **AIDA** -- Attention, Interest, Desire, Action. Copywriting framework for landing pages.
- **CTA** -- Call To Action. The button/link prompting the reader to click.
- **UTM** -- Urchin Tracking Module. URL parameters for tracking traffic sources.
- **FTC** -- Federal Trade Commission. Requires disclosure when promoting affiliate products.

### Niche Selection
Data-driven via API. Initial query shows top recurring programs:
- AI Video: Vidnoz (50-70%), Clipto.AI (50%), Pictory (20-50%), HeyGen (20%)
- AI Writing: Copy.ai (45%), Writesonic (30%), Rytr (30%), Jasper (25-30%)
- Email/Marketing SaaS: Beehiiv (50%), GetResponse (40-60%), Framer (50%)
- Automation: Make (35%), n8n (30%)

Final niche determined in Layer 1 by `niche-opportunity-finder`.

---

## Architecture

Four sequential layers. Each layer consumes the output of the previous one. Data flows through conversation context.

```
LAYER 1: INTELLIGENCE (Week 1-2)
  5 skills → Top 10 programs + 12-week roadmap

LAYER 2: CONTENT ENGINE (Week 3-6)
  8 skills → 8 blog posts + 30 social posts + 8 video scripts

LAYER 3: DEPLOYMENT (Week 7-8)
  7 skills → Website + 6 landing pages + bio link hub + email sequence

LAYER 4: OPTIMIZE & SCALE (Week 9-12)
  10 skills → Track, test, repurpose, paid ads, portfolio management

Cross-cutting: compliance-checker + skill-finder run at checkpoints.
Total: 32/32 skills exercised across 12 weeks.
```

---

## Layer 1: Intelligence (Week 1-2)

### Goal
Select top 10 recurring programs and produce a 12-week execution roadmap.

### Skill Sequence

| Step | Skill | Input | Output |
|------|-------|-------|--------|
| 1 | `affiliate-program-search` | query: "AI tools", filter: recurring, limit: 30 | Ranked table of 30 programs with 5-dimension scorecard (Earning, Content, Market, Competition, Trust) |
| 2 | `niche-opportunity-finder` | Results from step 1 | 3-5 sub-niches ranked with gap analysis |
| 3 | `commission-calculator` | Top 10 programs from steps 1+2 | Earning potential table: EPC, monthly recurring estimate, break-even timeline |
| 4 | `competitor-spy` | Sub-niches from step 2 | Top 5 competitors, content gaps, keyword opportunities |
| 5 | `funnel-planner` | All above + user profile | 12-week roadmap: which skill runs which week, KPIs per week |

### Deliverables
- `output/research/top-programs.md`
- `output/research/niche-analysis.md`
- `output/research/competitor-gaps.md`
- `output/research/roadmap.md`

### Success Criteria
At least 5 programs with recurring commission >= 25% and cookie >= 30 days.

### Test Method
- Compare program names, `reward_value`, `cookie_days` in skill outputs against `GET /api/v1/programs` response (or `affiliate-check` CLI output)
- Check scorecard math: verify dimension scores sum correctly, ranking order matches scores
- Confirm roadmap allocates <= 15 hours per week with buffer

---

## Layer 2: Content Engine (Week 3-6)

### Goal
Produce 8 SEO blog posts, 30+ social posts, and 8 video scripts targeting the programs selected in Layer 1.

### Blog Content (8 posts, 2/week)

| Week | Skill | Content | Target Keyword Pattern |
|------|-------|---------|----------------------|
| 3 | `affiliate-blog-builder` | Deep review of program #1 (top earner) | "best [program] review 2026" |
| 3 | `affiliate-blog-builder` | Deep review of program #2 | "is [program] worth it" |
| 4 | `comparison-post-writer` | Program #1 vs #2 head-to-head | "[A] vs [B] comparison" |
| 4 | `comparison-post-writer` | Top 3 in sub-niche | "best AI [category] tools" |
| 5 | `listicle-generator` | "Top 7 AI Tools with Recurring Affiliate Programs" | "best AI affiliate programs" |
| 5 | `how-to-tutorial-writer` | Tutorial using program #1 | "how to use [program]" |
| 6 | `affiliate-blog-builder` | Combined review covering programs #3 and #4 in one post | Long-tail keywords |
| 6 | `how-to-tutorial-writer` | Advanced tutorial combining 2 tools | "how to [workflow]" |

### Social Content (30+ posts)

| Skill | Count | Platform | Style |
|-------|-------|----------|-------|
| `viral-post-writer` | 10 | LinkedIn | Tips, case studies, "I tried X" |
| `twitter-thread-writer` | 8 | X/Twitter | Breakdowns, tool comparisons |
| `reddit-post-writer` | 6 | Reddit | Authentic reviews in r/SaaS, r/artificial, r/Entrepreneur |
| `tiktok-script-writer` | 8 | TikTok/Reels | Demo clips, before/after |

### Quality Gates
- Every piece of content runs through `compliance-checker` before publish (FTC disclosure)
- Blog posts scored by `seo-audit` (keyword density, meta tags, headings)
- Social posts checked for platform-appropriate tone and CTA clarity

### Deliverables
- `output/blog/` -- 8 blog posts in markdown
- `output/social/` -- 30+ social posts organized by platform (includes TikTok scripts in `output/social/tiktok/`)

### Test Method
- SEO score per blog post
- FTC disclosure present in every piece
- Chain test: blog output feeds into `content-repurposer` (tested in Layer 4)

---

## Layer 3: Deployment (Week 7-8)

### Goal
Deploy all content to live infrastructure: website, landing pages, bio link hub, email sequence, content calendar.

### Components

| Skill | Output | Details |
|-------|--------|---------|
| `github-pages-deployer` | Live website | Create GitHub repo, push blog content, enable Pages. Skill outputs deployable static site structure. Zero hosting cost. |
| `landing-page-creator` | 3 AIDA landing pages | Single-file HTML/CSS for top 3 earners. Mobile responsive, one clear CTA each. |
| `product-showcase-page` | 2 showcase pages | Deep-dive product pages with pros/cons, pricing, video embed. |
| `squeeze-page-builder` | 1 lead capture page | Email opt-in page offering a free resource (e.g. "Top 10 AI Tools Cheat Sheet") to build email list for nurture sequence. |
| `bio-link-deployer` | 1 hub link page | Linktree alternative. Aggregates blog, landing pages, social profiles, top affiliate links. Single URL for all bios. |
| `email-drip-sequence` | 7 email sequence | Welcome → Value → Review → Comparison → Offer → Follow-up → Re-engage. Each email has a natural affiliate CTA. |
| `social-media-scheduler` | 4-week (30-day) content calendar | Day, time, platform, post mapped out. Optimized for US timezone peak hours. |

### Deliverables
- `output/landing/` -- 7 HTML files (3 AIDA + 2 showcase + 1 squeeze page + 1 webinar registration)
- `output/hub/` -- bio link page HTML
- `output/email/` -- 7 email templates
- `output/calendar/` -- posting schedule CSV/markdown
- Live website on GitHub Pages

### Test Method
- Landing pages: mobile responsive, loads < 2s, CTA above fold, FTC disclosure present
- Bio link hub: all links functional, consistent design
- Email sequence: logical flow, each email < 300 words, clear CTA
- GitHub Pages: site deploys, all posts accessible, SEO meta tags correct
- Calendar: 4 weeks of content, no duplicates, peak hours match

---

## Layer 4: Optimize & Scale (Week 9-12)

### Goal
Measure performance, find winners, scale what works, cut what doesn't. This layer transforms moderate income into $2000+/month.

### Tracking & Analytics (Week 9)

| Skill | Purpose | Output |
|-------|---------|--------|
| `conversion-tracker` | UTM links for every affiliate link x channel. Attribution setup. | UTM link map + tracking system |
| `seo-audit` | Full audit of 8 blog posts across 10 dimensions. | Scorecard + prioritized fix list |
| `performance-report` | KPI dashboard: EPC, conversion rate, top pages, revenue by channel. | Weekly report template |

### Testing & Optimization (Week 10)

| Skill | Purpose | Output |
|-------|---------|--------|
| `ab-test-generator` | A/B variants: 3 headline variants per blog, 2 CTA variants per landing page, 3 email subject variants. | Test plan + variant content |
| `compliance-checker` | Full re-audit of all published content. | Compliance report + fix list |

### Scale (Week 11-12)

| Skill | Purpose | Output |
|-------|---------|--------|
| `content-repurposer` | Top 3 performing blogs → 5 pieces each (threads, posts, scripts, emails). | 15+ new content pieces |
| `paid-ad-copy-writer` | Ad copy for top 2 converting programs. Facebook, Google, TikTok Ads. 3 variants each. | 18 ad variants |
| `email-automation-builder` | Upgrade drip to branching flow: click → upsell, no click → re-engage, purchase → cross-sell. | Email automation blueprint |
| `multi-program-manager` | Portfolio review: which programs convert, which to drop, rebalance effort. | Portfolio strategy update |
| `self-improver` | Campaign retrospective: what worked, what didn't, lessons learned, next month's plan. | Improvement plan |
| `webinar-registration-page` | Create a webinar/event registration page promoting top converting program. Use as a high-intent funnel for warm leads. | Event page HTML |
| `skill-finder` | Run at the start of each layer to confirm correct skill selection for the current goal. Also used when uncertain which skill to apply. | Recommended skill + rationale |

### Test Method
- UTM tracking: verify links resolve correctly with parameters
- A/B variants: each variant sufficiently different, testable
- Math verification: commission calculations, EPC formulas
- Recommendations: actionable and specific

---

## Revenue Model

```
Month 1-2 (build phase):       $0-200      (traffic accumulating, content pipeline filling)
Month 3   (first conversions): $500-1000   (social traction, early SEO indexing, email list growing)
Month 4   (target milestone):  $1500-2000+ (recurring stacks, SEO ranking, paid ads kick in)
Month 5+  (compound effect):   $2500-4000+ (all channels mature, recurring compounds)
```

**SEO caveat:** New sites typically take 3-6 months to rank competitively. Month 3 revenue primarily comes from social media and direct traffic. SEO revenue ramps in months 4-6. Social content provides the "bridge income" while SEO builds.

**Content Engine capacity note:** 8 blog posts + 30 social posts + 8 scripts in 4 weeks is aggressive but feasible at 15h/week because AI generates first drafts -- human time is spent on editing, publishing, and strategy. Reduce scope if capacity is lower.

### Revenue by Channel (steady state)
- Blog SEO traffic → landing page → conversion: 40%
- Social media → bio link → conversion: 25%
- Email nurture → conversion: 20%
- Paid ads → landing page → conversion: 15%

### Compound Mechanics
Recurring commissions stack month over month. A customer acquired in month 2 continues paying commission in months 3, 4, 5... This creates a snowball where monthly revenue naturally increases even without new referrals.

---

## Testing Strategy: All 32 Skills

Every skill is tested through real execution, not synthetic tests.

| Layer | Skills (count) | Validation |
|-------|---------------|------------|
| L1 Intelligence | affiliate-program-search, niche-opportunity-finder, commission-calculator, competitor-spy, funnel-planner (5) | Data accuracy vs API, scorecard logic, roadmap feasibility |
| L2 Content | affiliate-blog-builder, comparison-post-writer, listicle-generator, how-to-tutorial-writer, viral-post-writer, twitter-thread-writer, reddit-post-writer, tiktok-script-writer (8) | SEO score, FTC compliance, platform tone, chain output validity |
| L3 Deployment | landing-page-creator, product-showcase-page, squeeze-page-builder, bio-link-deployer, github-pages-deployer, email-drip-sequence, social-media-scheduler (7) | Live functionality, mobile responsive, links valid, flow logic |
| L4 Optimize | conversion-tracker, seo-audit, ab-test-generator, performance-report, content-repurposer, paid-ad-copy-writer, email-automation-builder, multi-program-manager, self-improver, webinar-registration-page, skill-finder (11) | KPI tracking, variant quality, math accuracy, each recommendation includes a concrete action and target metric |
| Cross-cutting | compliance-checker (1) | Runs at every publish checkpoint across all layers |

**Total: 32/32 skills tested** through a 12-week real-world campaign.

---

## Output Directory Structure

```
output/
├── research/
│   ├── top-programs.md
│   ├── niche-analysis.md
│   ├── competitor-gaps.md
│   └── roadmap.md
├── blog/
│   ├── review-program-1.md
│   ├── review-program-2.md
│   ├── comparison-1-vs-2.md
│   ├── comparison-top-3.md
│   ├── listicle-top-7.md
│   ├── tutorial-program-1.md
│   ├── review-program-3-4.md
│   └── tutorial-advanced.md
├── social/
│   ├── linkedin/
│   ├── twitter/
│   ├── reddit/
│   └── tiktok/
├── landing/
│   ├── program-1.html
│   ├── program-2.html
│   ├── program-3.html
│   ├── showcase-1.html
│   ├── showcase-2.html
│   ├── squeeze-lead-capture.html
│   └── webinar-registration.html
├── hub/
│   └── bio-link.html
├── email/
│   ├── drip-sequence/
│   └── automation-blueprint/
├── calendar/
│   └── schedule.md
├── analytics/
│   ├── utm-map.md
│   ├── seo-audit-report.md
│   ├── performance-report.md
│   └── ab-test-plan.md
└── scale/
    ├── repurposed-content/
    ├── ad-copy/
    ├── portfolio-strategy.md
    └── retrospective.md
```

---

## Error Handling

| Scenario | Response |
|----------|----------|
| API returns < 5 recurring programs for a niche | Broaden search: remove tag filter, increase limit, try adjacent niches |
| Blog SEO score < 60/100 | Re-run with adjusted keywords, add internal links, improve meta tags |
| Landing page fails mobile test | Regenerate with explicit mobile-first constraint |
| Email sequence has broken logic | Review flow diagram, fix branching conditions, re-test |
| Program commission changes or discontinues | `multi-program-manager` identifies replacements from API data |
| Content fails FTC compliance | `compliance-checker` provides exact fixes; apply and re-check |
| GitHub Pages deploy fails | Check repo permissions, branch settings, and Pages config; redeploy |
| API returns empty or errors | Retry with backoff; fall back to web scraping `list.affitor.com` (see API.md Fallback section) |
| No ad budget available | Skip `paid-ad-copy-writer`; focus on organic channels. Save ad copy for later when budget available |

---

## Constraints

1. All program data must come from live Affitor API -- never fabricated
2. FTC disclosure required on every piece of affiliate content
3. Output must be portable (markdown, plain text, HTML) -- no platform lock-in
4. Follow each SKILL.md workflow exactly -- no skipping steps
5. Chain outputs between skills -- structured data passes through conversation context
