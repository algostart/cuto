# Agent + Skill Pipeline Orchestration — Design Spec

## Goal
Combine 20 Agency agents + 32 Affitor skills into 5 automated pipelines that drive the AI Affiliate Hub from $0 to $2000+/month recurring revenue by month 4.

## System Overview

### Assets
- **20 Agency Agents** (Cursor rules in `.cursor/rules/`): SEO, Content, Growth, Frontend, Analytics, LinkedIn, Twitter, TikTok, Reddit, Social Media, Ad Creative, UI Design, Performance, Code Review, Experiments, Brand, Legal, AI Citation, Trend Research, Orchestrator
- **32 Affitor Skills** (in `skills/`): research (4), content (4), blog (4), landing (4), distribution (4), analytics (4), automation (4), meta (4)
- **Live Site**: ai-affiliate-hub.vercel.app (22 HTML pages, 8 blog posts, 6 landing pages)
- **Output Archive**: 37 files in `output/` (research, blog, social, landing, email, analytics, scale)

### Revenue Model
| Month | Target | Primary Channel |
|-------|--------|----------------|
| 1 | $0-200 | Content + SEO foundation |
| 2 | $200-500 | Organic traffic + social distribution |
| 3 | $500-1000 | Email + paid ads + A/B optimization |
| 4 | $1000-2000+ | Scale winning channels + automation |

---

## Architecture: 5 Pipelines

```
┌─────────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR LAYER                        │
│              @agents-orchestrator + skill:skill-finder       │
│    Coordinates pipelines, resolves conflicts, schedules      │
└──────────┬──────────┬──────────┬──────────┬─────────────────┘
           │          │          │          │
     ┌─────▼──┐ ┌────▼───┐ ┌───▼────┐ ┌───▼────┐ ┌──────────┐
     │CONTENT │ │DISTRIB │ │CONVERT │ │ANALYTIC│ │ GROWTH   │
     │PIPELINE│ │PIPELINE│ │PIPELINE│ │PIPELINE│ │ PIPELINE │
     │  P1    │ │  P2    │ │  P3    │ │  P4    │ │   P5     │
     └────────┘ └────────┘ └────────┘ └────────┘ └──────────┘
```

### Pipeline 1: Content Factory
**Cadence**: 2-3 posts/week (reviews, comparisons, tutorials, listicles)
**Goal**: Produce SEO-optimized, FTC-compliant affiliate content

```
INPUT: Keyword opportunity or new AI tool

┌──────────────────────┐
│ RESEARCH STAGE       │
│ skill: affiliate-    │───▶ Program data (API)
│   program-search     │
│ skill: niche-        │───▶ Sub-niche analysis
│   opportunity-finder │
│ @trend-researcher    │───▶ Market validation
│ skill: competitor-spy│───▶ Content gaps
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ CREATION STAGE       │
│ skill: affiliate-    │───▶ Reviews (2000+ words)
│   blog-builder       │
│ skill: comparison-   │───▶ Comparison posts
│   post-writer        │
│ skill: how-to-       │───▶ Tutorials
│   tutorial-writer    │
│ skill: listicle-     │───▶ Listicle roundups
│   generator          │
│ @content-creator     │───▶ Polish copy, editorial voice
│ @seo-specialist      │───▶ On-page SEO optimization
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ PUBLISH STAGE        │
│ @frontend-developer  │───▶ Build HTML page
│ @code-reviewer       │───▶ Quality check
│ @performance-        │───▶ Core Web Vitals pass
│   benchmarker        │
│ Deploy to Vercel     │───▶ Live page
└──────────┬───────────┘
           ▼
OUTPUT: Published blog post → feeds P2 (Distribution)
```

**Files touched per cycle**:
- `output/blog/[slug].md` (markdown draft)
- `site/blog/[slug]/index.html` (published page)
- `site/sitemap.xml` (updated)

### Pipeline 2: Distribution Engine
**Cadence**: 5 posts/day total (1 LinkedIn + 1 Twitter + 1 Reddit + 1 TikTok + 1 rotating)
**Goal**: Amplify content reach across all social channels

```
INPUT: Published blog post from P1

┌──────────────────────┐
│ REPURPOSE STAGE      │
│ skill: content-      │───▶ 5 format variants per post
│   repurposer         │
│ @social-media-       │───▶ Platform-specific strategy
│   strategist         │
└──────────┬───────────┘
           ▼
┌──────────────────────────────────────────┐
│ PLATFORM STAGES (parallel)              │
│                                          │
│ @linkedin-content-creator ───▶ LinkedIn  │
│ skill: viral-post-writer                 │
│                                          │
│ @twitter-engager ───▶ Twitter/X          │
│ skill: twitter-thread-writer             │
│                                          │
│ @reddit-community-builder ───▶ Reddit    │
│ skill: reddit-post-writer                │
│                                          │
│ @tiktok-strategist ───▶ TikTok          │
│ skill: tiktok-script-writer              │
└──────────┬───────────────────────────────┘
           ▼
┌──────────────────────┐
│ SCHEDULE STAGE       │
│ skill: social-media- │───▶ Content calendar
│   scheduler          │
└──────────┬───────────┘
           ▼
OUTPUT: Scheduled social posts → feeds P4 (Analytics)
```

**Files touched per cycle**:
- `output/social/[platform]/[batch].md`
- `output/calendar/schedule.md`

### Pipeline 3: Conversion Machine
**Cadence**: Weekly optimization cycle
**Goal**: Convert traffic into affiliate clicks and email subscribers

```
INPUT: Traffic from P1 + P2

┌──────────────────────┐
│ LANDING STAGE        │
│ skill: landing-page- │───▶ AIDA landing pages
│   creator            │
│ skill: product-      │───▶ Showcase pages
│   showcase-page      │
│ skill: squeeze-page- │───▶ Lead capture
│   builder            │
│ @ui-designer         │───▶ Design improvements
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ NURTURE STAGE        │
│ skill: email-drip-   │───▶ Email sequences
│   sequence           │
│ @content-creator     │───▶ Email copywriting
│ skill: email-        │───▶ Branching automation
│   automation-builder │
│ skill: webinar-      │───▶ Webinar funnels
│   registration-page  │
│ @ui-designer         │───▶ Webinar page design
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ OPTIMIZE STAGE       │
│ @experiment-tracker  │───▶ A/B test management
│ skill: ab-test-      │───▶ Test variants
│   generator          │
│ @ad-creative-        │───▶ Paid ad copy
│   strategist         │
│ skill: paid-ad-copy- │───▶ 18 ad variants
│   writer             │
└──────────┬───────────┘
           ▼
OUTPUT: Optimized conversion paths → feeds P4 (Analytics)
```

**Files touched per cycle**:
- `output/landing/[page].html` → `site/landing/[slug]/index.html`
- `output/email/[sequence].md`
- `output/analytics/ab-test-plan.md`

### Pipeline 4: Analytics & Intelligence
**Cadence**: Weekly report, daily monitoring
**Goal**: Measure everything, identify what works, kill what doesn't

```
INPUT: Data from all pipelines

┌──────────────────────┐
│ TRACK STAGE          │
│ skill: conversion-   │───▶ UTM link map
│   tracker            │
│ @analytics-reporter  │───▶ KPI dashboard
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ DIAGNOSE STAGE       │
│ skill: seo-audit     │───▶ SEO health check
│ skill: performance-  │───▶ Revenue attribution
│   report             │
│ @performance-        │───▶ Site speed check
│   benchmarker        │
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ ACT STAGE            │
│ @growth-hacker       │───▶ Growth experiments
│ skill: multi-program-│───▶ Portfolio rebalance
│   manager            │
│ @legal-compliance-   │───▶ FTC audit
│   checker            │
│ skill: compliance-   │───▶ Automated compliance scan
│   checker            │
└──────────┬───────────┘
           ▼
OUTPUT: Action items → feed back into P1, P2, P3, P5
```

**Files touched per cycle**:
- `output/analytics/performance-report.md`
- `output/analytics/seo-audit-report.md`
- `output/scale/portfolio-strategy.md`

### Pipeline 5: Strategic Growth
**Cadence**: Monthly sprint
**Goal**: Find new opportunities, build authority, scale winners

```
INPUT: Insights from P4

┌──────────────────────┐
│ DISCOVER STAGE       │
│ @trend-researcher    │───▶ New AI tools/trends
│ skill: affiliate-    │───▶ New program evaluation
│   program-search     │
│ skill: commission-   │───▶ Revenue projections
│   calculator         │
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ AUTHORITY STAGE      │
│ @brand-guardian      │───▶ Brand consistency
│ @ai-citation-        │───▶ AI search visibility
│   strategist         │
│ skill: bio-link-     │───▶ Update link hub
│   deployer           │
└──────────┬───────────┘
           ▼
┌──────────────────────┐
│ SCALE STAGE          │
│ skill: funnel-planner│───▶ Updated roadmap
│ skill: self-improver │───▶ Retrospective
│ skill: skill-finder  │───▶ Skill audit
│ @agents-orchestrator │───▶ Re-prioritize agents
└──────────┬───────────┘
           ▼
OUTPUT: Updated strategy → resets P1-P4 priorities
```

---

## Weekly Operating Rhythm

| Day | Pipeline | Agents | Skills | Output |
|-----|----------|--------|--------|--------|
| **Mon** | P4 Analytics | @analytics-reporter, @seo-specialist | performance-report, seo-audit | Weekly KPI report |
| **Tue** | P1 Content | @trend-researcher, @content-creator | affiliate-blog-builder, affiliate-program-search | Blog draft |
| **Wed** | P1 Content | @seo-specialist, @frontend-developer | — | Published post |
| **Thu** | P2 Distribution | @linkedin-content-creator, @twitter-engager, @reddit-community-builder, @tiktok-strategist | viral-post-writer, content-repurposer | Social posts scheduled |
| **Fri** | P3 Conversion | @experiment-tracker, @ad-creative-strategist, @ui-designer | ab-test-generator, landing-page-creator | Optimization actions |
| **Monthly** | P5 Growth | @trend-researcher, @brand-guardian, @ai-citation-strategist | funnel-planner, self-improver | Strategy update |

---

## Agent-Skill Mapping (Complete)

### 20 Agents → Role in Pipeline

| Agent | Pipeline | Stage | Primary Skill Chain |
|-------|----------|-------|-------------------|
| @seo-specialist | P1, P4 | Create, Diagnose | seo-audit |
| @content-creator | P1 | Create | affiliate-blog-builder |
| @growth-hacker | P4, P5 | Act, Scale | funnel-planner |
| @frontend-developer | P1 | Publish | github-pages-deployer |
| @analytics-reporter | P4 | Track | performance-report, conversion-tracker |
| @linkedin-content-creator | P2 | Platform | viral-post-writer |
| @twitter-engager | P2 | Platform | twitter-thread-writer |
| @tiktok-strategist | P2 | Platform | tiktok-script-writer |
| @reddit-community-builder | P2 | Platform | reddit-post-writer |
| @social-media-strategist | P2 | Repurpose | content-repurposer, social-media-scheduler |
| @ad-creative-strategist | P3 | Optimize | paid-ad-copy-writer |
| @ui-designer | P3 | Landing | landing-page-creator, product-showcase-page |
| @performance-benchmarker | P1, P4 | Publish, Diagnose | — |
| @code-reviewer | P1 | Publish | — |
| @experiment-tracker | P3 | Optimize | ab-test-generator |
| @brand-guardian | P5 | Authority | — |
| @legal-compliance-checker | P4 | Act | — (FTC from shared/references/) |
| @ai-citation-strategist | P5 | Authority | — |
| @trend-researcher | P1, P5 | Research, Discover | niche-opportunity-finder |
| @agents-orchestrator | ALL | Coordination | skill-finder |

### 32 Skills → Pipeline Assignment

| Skill | Pipeline | Stage | Paired Agent |
|-------|----------|-------|-------------|
| affiliate-program-search | P1, P5 | Research | @trend-researcher |
| niche-opportunity-finder | P1 | Research | @trend-researcher |
| commission-calculator | P5 | Discover | @trend-researcher |
| competitor-spy | P1 | Research | @seo-specialist |
| funnel-planner | P5 | Scale | @growth-hacker |
| affiliate-blog-builder | P1 | Create | @content-creator |
| viral-post-writer | P2 | Platform | @linkedin-content-creator |
| twitter-thread-writer | P2 | Platform | @twitter-engager |
| reddit-post-writer | P2 | Platform | @reddit-community-builder |
| tiktok-script-writer | P2 | Platform | @tiktok-strategist |
| landing-page-creator | P3 | Landing | @ui-designer |
| product-showcase-page | P3 | Landing | @ui-designer |
| squeeze-page-builder | P3 | Landing | @ui-designer |
| bio-link-deployer | P5 | Authority | @brand-guardian |
| email-drip-sequence | P3 | Nurture | @content-creator |
| email-automation-builder | P3 | Nurture | @content-creator |
| social-media-scheduler | P2 | Schedule | @social-media-strategist |
| github-pages-deployer | P1 | Publish | @frontend-developer |
| webinar-registration-page | P3 | Nurture | @ui-designer |
| conversion-tracker | P4 | Track | @analytics-reporter |
| seo-audit | P4 | Diagnose | @seo-specialist |
| ab-test-generator | P3 | Optimize | @experiment-tracker |
| performance-report | P4 | Diagnose | @analytics-reporter |
| content-repurposer | P2 | Repurpose | @social-media-strategist |
| paid-ad-copy-writer | P3 | Optimize | @ad-creative-strategist |
| multi-program-manager | P4 | Act | @growth-hacker |
| comparison-post-writer | P1 | Create | @content-creator |
| how-to-tutorial-writer | P1 | Create | @content-creator |
| listicle-generator | P1 | Create | @content-creator |
| compliance-checker | P4 | Act | @legal-compliance-checker |
| self-improver | P5 | Scale | — |
| skill-finder | ALL | Coordination | @agents-orchestrator |

---

## Deployment Commands

### Pipeline 1: Content Factory
```
# RESEARCH
@trend-researcher What new AI tools have affiliate programs this week?
skill: affiliate-program-search → output/research/

# CREATE
skill: affiliate-blog-builder → output/blog/[slug].md
@content-creator Polish this draft for editorial voice
@seo-specialist Optimize for target keyword "[keyword]"

# PUBLISH
@frontend-developer Build page at site/blog/[slug]/index.html
python build.py
npx vercel --token $VERCEL_TOKEN --yes --prod --scope nammetask-5019s-projects
```

### Pipeline 2: Distribution
```
# REPURPOSE
skill: content-repurposer [blog-post] → 5 formats
@social-media-strategist Plan cross-platform distribution

# PLATFORMS (parallel)
@linkedin-content-creator + skill: viral-post-writer → LinkedIn
@twitter-engager + skill: twitter-thread-writer → Twitter
@reddit-community-builder + skill: reddit-post-writer → Reddit
@tiktok-strategist + skill: tiktok-script-writer → TikTok

# SCHEDULE
skill: social-media-scheduler → output/calendar/
```

### Pipeline 3: Conversion
```
# OPTIMIZE
@experiment-tracker Design A/B test for [element]
skill: ab-test-generator → output/analytics/ab-test-plan.md
@ad-creative-strategist Write 3 ad variants for [program]
skill: paid-ad-copy-writer → output/scale/ad-copy/

# LANDING PAGES
@ui-designer Improve [landing-page] conversion
skill: landing-page-creator → site/landing/[slug]/
```

### Pipeline 4: Analytics
```
# WEEKLY
@analytics-reporter Create weekly KPI dashboard
skill: performance-report → output/analytics/
skill: seo-audit → output/analytics/seo-audit-report.md
@legal-compliance-checker Audit FTC disclosures
```

### Pipeline 5: Growth (Monthly)
```
@trend-researcher Market scan for new opportunities
skill: commission-calculator → revenue projections
@brand-guardian Brand voice audit
@ai-citation-strategist Optimize for AI search engines
skill: self-improver → retrospective
```

---

## Pipeline Handoff Formats

### P1 → P2 (Content → Distribution)
When P1 publishes a post, it produces a handoff record:
```
slug: vidnoz-review-2026
path: site/blog/vidnoz-review-2026/index.html
title: "Best Vidnoz Review 2026"
target_keyword: "best vidnoz review 2026"
programs: [vidnoz]
published: 2026-03-20
```
P2 reads this to know which post to repurpose and which affiliate links to include.

### P2 → P4 (Distribution → Analytics)
Each social post batch records:
```
source_slug: vidnoz-review-2026
platform: linkedin
posts_count: 3
utm_campaign: vidnoz-review-linkedin
scheduled_dates: [2026-03-21, 2026-03-23, 2026-03-25]
```
P4 uses this to correlate traffic spikes with distribution activity.

### P4 → P1/P3/P5 (Analytics → Action)
Weekly report flags action items:
```
action: refresh_content | new_content | optimize_landing | scale_channel | deprioritize
target: slug or program name
reason: "traffic dropped 30%" | "high EPC" | "low conversion"
priority: high | medium | low
assigned_pipeline: P1 | P3 | P5
```

## Build System Note

`build.py` has hardcoded `BLOG_SLUGS` and `LANDING_MAP` dicts. When adding new content:
1. Add the new slug mapping to `build.py`
2. Run `python build.py` to regenerate `site/`
3. Deploy with `npx vercel --token $VERCEL_TOKEN --yes --prod --scope nammetask-5019s-projects`

Sitemap auto-updates from `build.py` — no manual edits needed.

---

## Success Metrics

| Metric | Month 1 | Month 2 | Month 3 | Month 4 |
|--------|---------|---------|---------|---------|
| Blog posts (cumulative) | 8+4=12 | 20 | 30 | 40 |
| Organic sessions/mo | 500 | 2,000 | 5,000 | 10,000 |
| Email subscribers | 50 | 200 | 500 | 1,000 |
| Affiliate clicks/mo | 100 | 500 | 1,500 | 3,000 |
| Revenue (MRR) | $50-200 | $200-500 | $500-1000 | $1000-2000+ |
| Content pieces total | 50 | 120 | 200 | 300 |

## Constraints
- All content must include FTC disclosure (shared/references/ftc-compliance.md)
- API data only — never fabricate commission rates
- Portable output — markdown/HTML, no platform lock-in
- Build with `python build.py` → deploy with `npx vercel`

## Error Handling
- If Affitor API is down: use cached data from output/research/
- If Vercel deploy fails: fall back to GitHub Pages
- If agent output is low quality: re-run with more specific prompt
- If metric targets missed by >50%: trigger P5 Growth Sprint early
