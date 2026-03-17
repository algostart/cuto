# Authority Hub + Scale Machine Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Execute all 32 affiliate-skills across a 12-week funnel to build an affiliate marketing system generating $2000+/month by month 4.

**Architecture:** 4 sequential layers (Intelligence → Content → Deployment → Optimize). Each layer's output feeds the next via conversation context. Skills read from `skills/<stage>/<skill-name>/SKILL.md` and output to `output/<category>/`.

**Tech Stack:** Affitor API (`list.affitor.com/api/v1`), affiliate-skills SKILL.md workflows, GitHub Pages, HTML/CSS landing pages.

**Spec:** `docs/superpowers/specs/2026-03-17-authority-hub-affiliate-design.md`

---

## Pre-Flight: Project Setup

### Task 0: Create output directory structure and verify API

**Files:**
- Create: `output/` directory tree
- Verify: `.env` contains `AFFITOR_API_KEY`

- [ ] **Step 1: Create full output directory structure**

```bash
mkdir -p output/research output/blog output/social/linkedin output/social/twitter output/social/reddit output/social/tiktok output/landing output/hub output/email/drip-sequence output/email/automation-blueprint output/calendar output/analytics output/scale/repurposed-content output/scale/ad-copy
```

- [ ] **Step 2: Verify API key works with unlimited access**

```bash
# PowerShell
$headers = @{ Authorization = "Bearer $(Get-Content .env | Select-String 'AFFITOR_API_KEY' | ForEach-Object { $_ -replace 'AFFITOR_API_KEY=','' })" }
$r = Invoke-RestMethod -Uri "https://list.affitor.com/api/v1/programs?q=AI&sort=top&limit=10" -Headers $headers
Write-Host "Count: $($r.count) | Tier: $($r.tier)"
```

Expected: `Count: 10 | Tier:` (no "free" tier means unlimited access)

- [ ] **Step 3: Verify skill files are accessible**

Read `skills/research/affiliate-program-search/SKILL.md` and confirm it contains a workflow section.

- [ ] **Step 4: Add output/ to .gitignore**

Append `output/` to `.gitignore` -- output contains affiliate links and personal content, should not be in the repo.

- [ ] **Step 5: Commit setup**

```bash
git add .gitignore
git commit -m "chore: add output directory to gitignore"
```

---

## Layer 1: Intelligence (Week 1-2)

### Task 1: Research affiliate programs with affiliate-program-search

**Files:**
- Read: `skills/research/affiliate-program-search/SKILL.md`
- Read: `API.md` (for API reference)
- Create: `output/research/top-programs.md`

- [ ] **Step 1: Read the skill file**

Read `skills/research/affiliate-program-search/SKILL.md` fully. Note the input schema, workflow steps, and output schema.

- [ ] **Step 2: Prepare input**

Input for the skill:
```
query: "AI tools"
filters: reward_type=cps_recurring, limit=30
context: Looking for programs with recurring commission >= 20%, cookie >= 30 days
```

- [ ] **Step 3: Execute skill workflow**

Follow the SKILL.md workflow exactly. The skill will:
1. Call `GET /api/v1/programs?q=AI&reward_type=cps_recurring&sort=top&limit=30` with auth header
2. Score each program on 5 dimensions (Earning, Content, Market, Competition, Trust)
3. Rank and recommend top pick

- [ ] **Step 4: Validate output**

Check output against API response:
- All program names exist in API data
- `reward_value`, `reward_type`, `cookie_days` match API fields exactly
- Scorecard dimensions total correctly
- Top 10 selection includes programs with commission >= 25%

- [ ] **Step 5: Save output**

Save the full skill output (ranked table + scorecard + recommendation) to `output/research/top-programs.md`.

- [ ] **Step 6: Commit**

```bash
git add output/research/top-programs.md
git commit -m "research: top 10 recurring AI affiliate programs"
```

---

### Task 2: Find niche opportunities with niche-opportunity-finder

**Files:**
- Read: `skills/research/niche-opportunity-finder/SKILL.md`
- Input: `output/research/top-programs.md` (from Task 1)
- Create: `output/research/niche-analysis.md`

- [ ] **Step 1: Read the skill file**

Read `skills/research/niche-opportunity-finder/SKILL.md`. Note inputs, workflow, outputs.

- [ ] **Step 2: Execute skill with Task 1 output as context**

Provide the top-programs.md content as input context. The skill should:
1. Analyze the 30 programs for sub-niche clusters
2. Identify 3-5 sub-niches (e.g. AI video, AI writing, AI audio)
3. Rank by opportunity score (demand vs competition)
4. Perform gap analysis

- [ ] **Step 3: Validate output**

- At least 3 sub-niches identified
- Each sub-niche has >= 3 programs backing it
- Gap analysis identifies specific content opportunities
- Rankings have clear reasoning

- [ ] **Step 4: Save to `output/research/niche-analysis.md`**

- [ ] **Step 5: Commit**

```bash
git add output/research/niche-analysis.md
git commit -m "research: niche opportunity analysis - sub-niches ranked"
```

---

### Task 3: Calculate commissions with commission-calculator

**Files:**
- Read: `skills/research/commission-calculator/SKILL.md`
- Input: `output/research/top-programs.md` + `output/research/niche-analysis.md`
- Create: `output/research/commission-projections.md`

- [ ] **Step 1: Read the skill file**

Read `skills/research/commission-calculator/SKILL.md`.

- [ ] **Step 2: Execute skill**

Provide top 10 programs as input. The skill calculates:
- EPC (Earnings Per Click) estimates
- Monthly recurring revenue projections at different referral volumes
- Break-even timeline
- Comparison table across programs

- [ ] **Step 3: Validate math**

- Verify: if program is 30% recurring on $50/month plan → $15/month per referral
- Check EPC estimates are reasonable ($0.50-$5.00 range for SaaS)
- Break-even timeline accounts for ramp-up period

- [ ] **Step 4: Save to `output/research/commission-projections.md`**

- [ ] **Step 5: Commit**

```bash
git add output/research/commission-projections.md
git commit -m "research: commission projections for top 10 programs"
```

---

### Task 4: Spy on competitors with competitor-spy

**Files:**
- Read: `skills/research/competitor-spy/SKILL.md`
- Input: `output/research/niche-analysis.md`
- Create: `output/research/competitor-gaps.md`

- [ ] **Step 1: Read the skill file**

Read `skills/research/competitor-spy/SKILL.md`.

- [ ] **Step 2: Execute skill**

Input the chosen sub-niches. The skill identifies:
- Top 5 competitors in each sub-niche
- Their content strategy (what they publish, where, how often)
- Content gaps (topics they miss)
- Keyword opportunities (underserved search terms)

- [ ] **Step 3: Validate**

- Competitors should be real websites/blogs -- verify at least 3 competitor URLs resolve and return relevant content
- Content gaps should be specific and actionable
- Keyword suggestions should be realistic for a new site

- [ ] **Step 4: Save to `output/research/competitor-gaps.md`**

- [ ] **Step 5: Commit**

```bash
git add output/research/competitor-gaps.md
git commit -m "research: competitor analysis and content gaps"
```

---

### Task 5: Plan the funnel with funnel-planner

**Files:**
- Read: `skills/meta/funnel-planner/SKILL.md`
- Input: All 4 previous outputs + user profile
- Create: `output/research/roadmap.md`

- [ ] **Step 1: Read the skill file**

Read `skills/meta/funnel-planner/SKILL.md`.

- [ ] **Step 2: Execute skill**

Provide all Layer 1 outputs plus user profile:
```
Profile: beginner, 15h/week, all skills (content/web/social/SEO/code), English market
Top programs: [from top-programs.md]
Niche: [from niche-analysis.md]
Commissions: [from commission-projections.md]
Gaps: [from competitor-gaps.md]
```

The skill creates a week-by-week roadmap mapping skills to timeline with KPIs.

- [ ] **Step 3: Validate roadmap**

- Each week totals <= 15 hours of work
- Skills are sequenced correctly (research before content, content before deployment)
- KPIs are measurable (not vague)
- All 32 skills appear in the roadmap

- [ ] **Step 4: Save to `output/research/roadmap.md`**

- [ ] **Step 5: Commit**

```bash
git add output/research/roadmap.md
git commit -m "research: 12-week funnel roadmap complete"
```

- [ ] **Step 6: LAYER 1 CHECKPOINT**

Review all 5 outputs in `output/research/`. Confirm:
- Top 10 programs selected with recurring >= 25%
- Sub-niche chosen
- Commission math checks out
- Competitor gaps identified
- Roadmap is actionable

Run `skill-finder` to confirm Layer 2 skill selection is correct before proceeding.

---

## Layer 2: Content Engine (Week 3-6)

> **Gate:** Before starting Layer 2, run `skill-finder` (read `skills/meta/skill-finder/SKILL.md`) to confirm the 8 content skills are the right ones for the chosen niche and programs. Adjust if needed.

### Task 6: Blog post #1 -- Deep review of top program

**Files:**
- Read: `skills/blog/affiliate-blog-builder/SKILL.md`
- Read: `shared/references/ftc-compliance.md`
- Input: Program #1 from `output/research/top-programs.md`
- Create: `output/blog/review-program-1.md`

- [ ] **Step 1: Read the skill file and FTC compliance reference**

Read `skills/blog/affiliate-blog-builder/SKILL.md` and `shared/references/ftc-compliance.md`.

- [ ] **Step 2: Execute skill for program #1**

Input: the #1 ranked program from top-programs.md with all its API data.
Target keyword: "best [program-name] review 2026"
Format: deep review (2000+ words, SEO optimized)

- [ ] **Step 3: Validate output**

- FTC disclosure present near the top
- Target keyword in title, H1, first paragraph, meta description
- Pros and cons section included
- Affiliate link CTA present
- Word count >= 2000
- Structured with H2/H3 headings

- [ ] **Step 4: Run compliance-checker**

Read `skills/meta/compliance-checker/SKILL.md` and run it against the blog post. Fix any issues.

- [ ] **Step 5: Save to `output/blog/review-program-1.md`**

- [ ] **Step 6: Commit**

```bash
git add output/blog/review-program-1.md
git commit -m "blog: deep review of [program-1-name]"
```

---

### Task 7: Blog post #2 -- Deep review of program #2

Same workflow as Task 6 but for program #2.

**Files:**
- Read: `skills/blog/affiliate-blog-builder/SKILL.md`
- Input: Program #2 from `output/research/top-programs.md`
- Create: `output/blog/review-program-2.md`

- [ ] **Step 1: Execute affiliate-blog-builder for program #2**

Target keyword: "is [program-2-name] worth it"

- [ ] **Step 2: Validate (same criteria as Task 6)**
- [ ] **Step 3: Run compliance-checker**
- [ ] **Step 4: Save to `output/blog/review-program-2.md`**
- [ ] **Step 5: Commit**

```bash
git add output/blog/review-program-2.md
git commit -m "blog: deep review of [program-2-name]"
```

---

### Task 8: Blog post #3 -- Comparison: program #1 vs #2

**Files:**
- Read: `skills/blog/comparison-post-writer/SKILL.md`
- Input: `output/blog/review-program-1.md` + `output/blog/review-program-2.md`
- Create: `output/blog/comparison-1-vs-2.md`

- [ ] **Step 1: Read the skill file**

Read `skills/blog/comparison-post-writer/SKILL.md`.

- [ ] **Step 2: Execute skill**

Input both program reviews. Target keyword: "[program-1] vs [program-2] comparison"

- [ ] **Step 3: Validate**

- Side-by-side comparison table present
- Both programs represented fairly
- Clear winner recommendation with reasoning
- FTC disclosure present

- [ ] **Step 4: Run compliance-checker**
- [ ] **Step 5: Save to `output/blog/comparison-1-vs-2.md`**
- [ ] **Step 6: Commit**

```bash
git add output/blog/comparison-1-vs-2.md
git commit -m "blog: comparison [program-1] vs [program-2]"
```

---

### Task 9: Blog post #4 -- Top 3 comparison in sub-niche

**Files:**
- Read: `skills/blog/comparison-post-writer/SKILL.md`
- Input: `output/research/top-programs.md` + `output/research/niche-analysis.md`
- Create: `output/blog/comparison-top-3.md`

- [ ] **Step 1: Execute comparison-post-writer for top 3 programs in chosen sub-niche**
- [ ] **Step 2: Validate (comparison table, FTC disclosure, clear ranking)**
- [ ] **Step 3: Run compliance-checker**
- [ ] **Step 4: Save to `output/blog/comparison-top-3.md`**
- [ ] **Step 5: Commit**

```bash
git add output/blog/comparison-top-3.md
git commit -m "blog: top 3 [sub-niche] tools comparison"
```

---

### Task 10: Blog post #5 -- Listicle "Top 7 AI Tools"

**Files:**
- Read: `skills/blog/listicle-generator/SKILL.md`
- Create: `output/blog/listicle-top-7.md`

- [ ] **Step 1: Read the skill file**

Read `skills/blog/listicle-generator/SKILL.md`.

- [ ] **Step 2: Execute skill**

Title: "Top 7 AI Tools with Recurring Affiliate Programs in 2026"
Target keyword: "best AI affiliate programs"
Include top 7 programs from research with mini-reviews.

- [ ] **Step 3: Validate**

- 7 programs listed with brief reviews
- Each has affiliate link CTA
- FTC disclosure
- Numbered list format with consistent structure

- [ ] **Step 4: Run compliance-checker**
- [ ] **Step 5: Save to `output/blog/listicle-top-7.md`**
- [ ] **Step 6: Commit**

```bash
git add output/blog/listicle-top-7.md
git commit -m "blog: top 7 AI recurring affiliate programs listicle"
```

---

### Task 11: Blog post #6 -- Tutorial using program #1

**Files:**
- Read: `skills/blog/how-to-tutorial-writer/SKILL.md`
- Create: `output/blog/tutorial-program-1.md`

- [ ] **Step 1: Read the skill file**

Read `skills/blog/how-to-tutorial-writer/SKILL.md`.

- [ ] **Step 2: Execute skill**

Write a step-by-step tutorial showing how to use program #1 for a specific workflow.
Target keyword: "how to use [program-1-name]"

- [ ] **Step 3: Validate**

- Step-by-step numbered instructions
- Screenshots/placeholder descriptions
- Program naturally integrated (not forced)
- FTC disclosure

- [ ] **Step 4: Run compliance-checker**
- [ ] **Step 5: Save to `output/blog/tutorial-program-1.md`**
- [ ] **Step 6: Commit**

```bash
git add output/blog/tutorial-program-1.md
git commit -m "blog: how-to tutorial for [program-1-name]"
```

---

### Task 12: Blog posts #7-8 -- Combined review + Advanced tutorial

**Files:**
- Read: `skills/blog/affiliate-blog-builder/SKILL.md` + `skills/blog/how-to-tutorial-writer/SKILL.md`
- Create: `output/blog/review-program-3-4.md` + `output/blog/tutorial-advanced.md`

- [ ] **Step 1: Execute affiliate-blog-builder for combined review of programs #3 and #4** (~15 min)
- [ ] **Step 2: Validate output (FTC, SEO, structure)**
- [ ] **Step 3: Run compliance-checker**
- [ ] **Step 4: Save to `output/blog/review-program-3-4.md`**
- [ ] **Step 5: Commit review**

```bash
git add output/blog/review-program-3-4.md
git commit -m "blog: combined review programs 3-4"
```

- [ ] **Step 6: Execute how-to-tutorial-writer for advanced tutorial combining 2 tools** (~15 min)
- [ ] **Step 7: Validate output (step-by-step, FTC, CTA)**
- [ ] **Step 8: Run compliance-checker**
- [ ] **Step 9: Save to `output/blog/tutorial-advanced.md`**
- [ ] **Step 10: Commit tutorial**

```bash
git add output/blog/review-program-3-4.md output/blog/tutorial-advanced.md
git commit -m "blog: combined review programs 3-4 + advanced tutorial"
```

---

### Task 13: Social content -- 10 LinkedIn posts

**Files:**
- Read: `skills/content/viral-post-writer/SKILL.md`
- Create: `output/social/linkedin/posts-01-10.md`

- [ ] **Step 1: Read the skill file**

Read `skills/content/viral-post-writer/SKILL.md`.

- [ ] **Step 2: Execute skill 10 times with different angles**

Generate LinkedIn posts in 2 batches (~10 min each):

**Batch A (posts 1-5):** 2x "I tried X for 30 days" stories + 2x tips/value posts + 1x case study
**Batch B (posts 6-10):** 1x "I tried X" story + 1x tips post + 1x case study + 2x hot take/opinion

Each must include the program naturally + FTC disclosure (short format for social).

- [ ] **Step 3: Validate each post**

- Platform-appropriate tone (professional, value-first)
- FTC disclosure present (e.g., "Affiliate link" or "#ad")
- CTA present but not aggressive
- 150-300 words each

- [ ] **Step 4: Save to `output/social/linkedin/posts-01-10.md`**
- [ ] **Step 5: Commit**

```bash
git add output/social/linkedin/
git commit -m "content: 10 LinkedIn viral posts"
```

---

### Task 14: Social content -- 8 Twitter/X threads

**Files:**
- Read: `skills/content/twitter-thread-writer/SKILL.md`
- Create: `output/social/twitter/threads-01-08.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute skill -- 8 threads with hooks, breakdowns, tool comparisons**
- [ ] **Step 3: Validate (thread hook, 5-10 tweets each, FTC disclosure, CTA in last tweet)**
- [ ] **Step 4: Save to `output/social/twitter/threads-01-08.md`**
- [ ] **Step 5: Commit**

```bash
git add output/social/twitter/
git commit -m "content: 8 Twitter/X threads"
```

---

### Task 15: Social content -- 6 Reddit posts

**Files:**
- Read: `skills/content/reddit-post-writer/SKILL.md`
- Create: `output/social/reddit/posts-01-06.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute skill -- 6 authentic Reddit posts for r/SaaS, r/artificial, r/Entrepreneur**
- [ ] **Step 3: Validate (authentic tone, not salesy, disclosure present, subreddit rules followed)**
- [ ] **Step 4: Save to `output/social/reddit/posts-01-06.md`**
- [ ] **Step 5: Commit**

```bash
git add output/social/reddit/
git commit -m "content: 6 Reddit posts for SaaS and AI subreddits"
```

---

### Task 16: Social content -- 8 TikTok scripts

**Files:**
- Read: `skills/content/tiktok-script-writer/SKILL.md`
- Create: `output/social/tiktok/scripts-01-08.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute skill -- 8 short-form video scripts (demo clips, before/after)**
- [ ] **Step 3: Validate (15-60 second scripts, hook in first 3 seconds, FTC disclosure, CTA)**
- [ ] **Step 4: Save to `output/social/tiktok/scripts-01-08.md`**
- [ ] **Step 5: Commit**

```bash
git add output/social/tiktok/
git commit -m "content: 8 TikTok video scripts"
```

- [ ] **Step 6: LAYER 2 CHECKPOINT**

Review all content in `output/blog/` and `output/social/`. Run `seo-audit` on all 8 blog posts (read `skills/analytics/seo-audit/SKILL.md`). Run `compliance-checker` on all social posts. Fix any issues before proceeding to Layer 3.

---

## Layer 3: Deployment (Week 7-8)

> **Gate:** Before starting Layer 3, run `skill-finder` to confirm the 7 deployment skills match the content and programs produced in Layer 2. Adjust if needed.

### Task 17: Create landing pages for top 3 programs

**Files:**
- Read: `skills/landing/landing-page-creator/SKILL.md`
- Create: `output/landing/program-1.html`, `output/landing/program-2.html`, `output/landing/program-3.html`

- [ ] **Step 1: Read the skill file**

Read `skills/landing/landing-page-creator/SKILL.md`.

- [ ] **Step 2: Execute skill for program #1**

AIDA framework. Single-file HTML/CSS. Mobile responsive. One clear CTA. FTC disclosure. Program data from API.

- [ ] **Step 3: Validate program-1.html**

Open in browser. Check:
- Mobile responsive (resize to 375px width)
- CTA visible above fold
- FTC disclosure present
- Load time < 2s (single file, no dependencies)
- All links work

- [ ] **Step 4: Repeat for programs #2 and #3**
- [ ] **Step 5: Save all 3 to `output/landing/`**
- [ ] **Step 6: Commit**

```bash
git add output/landing/program-1.html output/landing/program-2.html output/landing/program-3.html
git commit -m "landing: 3 AIDA landing pages for top programs"
```

---

### Task 18: Create 2 product showcase pages

**Files:**
- Read: `skills/landing/product-showcase-page/SKILL.md`
- Create: `output/landing/showcase-1.html`, `output/landing/showcase-2.html`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute for top 2 highest-commission programs -- deep-dive pages with pros/cons, pricing, video embed section**
- [ ] **Step 3: Validate (mobile responsive, pricing table, CTA, FTC disclosure)**
- [ ] **Step 4: Save and commit**

```bash
git add output/landing/showcase-1.html output/landing/showcase-2.html
git commit -m "landing: 2 product showcase pages"
```

---

### Task 19: Create squeeze page for lead capture

**Files:**
- Read: `skills/landing/squeeze-page-builder/SKILL.md`
- Create: `output/landing/squeeze-lead-capture.html`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- create email opt-in page offering "Top 10 AI Tools Cheat Sheet" free resource**
- [ ] **Step 3: Validate (email input field, compelling headline, single CTA, mobile responsive)**
- [ ] **Step 4: Save and commit**

```bash
git add output/landing/squeeze-lead-capture.html
git commit -m "landing: lead capture squeeze page"
```

---

### Task 20: Create bio link hub

**Files:**
- Read: `skills/distribution/bio-link-deployer/SKILL.md`
- Create: `output/hub/bio-link.html`

- [ ] **Step 1: Read the skill file**

Read `skills/distribution/bio-link-deployer/SKILL.md`.

- [ ] **Step 2: Execute skill**

Collect all links: 8 blog posts, 6 landing pages (3 AIDA + 2 showcase + 1 squeeze), social profiles, top affiliate links. Generate Linktree-alternative page.

- [ ] **Step 3: Validate**

- All links functional
- Consistent design / branding
- Mobile-first layout
- FTC disclosure on page

- [ ] **Step 4: Save to `output/hub/bio-link.html`**
- [ ] **Step 5: Commit**

```bash
git add output/hub/bio-link.html
git commit -m "distribution: bio link hub page"
```

---

### Task 21: Create email drip sequence

**Files:**
- Read: `skills/distribution/email-drip-sequence/SKILL.md`
- Create: `output/email/drip-sequence/emails-1-7.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- 7 email sequence: Welcome → Value → Review → Comparison → Offer → Follow-up → Re-engage**
- [ ] **Step 3: Validate (each email < 300 words, clear CTA, FTC disclosure, logical flow between emails)**
- [ ] **Step 4: Run compliance-checker on all 7 emails**
- [ ] **Step 5: Save and commit**

```bash
git add output/email/drip-sequence/
git commit -m "distribution: 7-email drip sequence"
```

---

### Task 22: Create content calendar

**Files:**
- Read: `skills/distribution/social-media-scheduler/SKILL.md`
- Create: `output/calendar/schedule.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- 30-day calendar mapping all social content to dates, times, platforms**
- [ ] **Step 3: Validate (US timezone peak hours, no duplicates, all 32 social posts scheduled, even distribution)**
- [ ] **Step 4: Save and commit**

```bash
git add output/calendar/schedule.md
git commit -m "distribution: 30-day social media calendar"
```

---

### Task 23: Deploy to GitHub Pages

**Files:**
- Read: `skills/distribution/github-pages-deployer/SKILL.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- create deployable static site structure from all blog posts and landing pages**
- [ ] **Step 3: Create GitHub repo and push**
- [ ] **Step 4: Enable GitHub Pages in repo settings**
- [ ] **Step 5: Validate -- site is live, all pages accessible, SEO meta tags correct**
- [ ] **Step 6: Commit deployment config**

```bash
git commit -m "distribution: GitHub Pages deployment complete"
```

- [ ] **Step 7: LAYER 3 CHECKPOINT**

Verify all deployed assets:
- Website live on GitHub Pages with 8 blog posts
- 7 landing pages (3 AIDA + 2 showcase + 1 squeeze + 1 webinar-registration later)
- Bio link hub functional
- Email sequence ready
- Content calendar complete

---

## Layer 4: Optimize & Scale (Week 9-12)

> **Gate:** Before starting Layer 4, run `skill-finder` to confirm the 11 optimization skills are appropriate given Layer 3 results. Adjust if needed.

### Task 24: Set up conversion tracking

**Files:**
- Read: `skills/analytics/conversion-tracker/SKILL.md`
- Create: `output/analytics/utm-map.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- generate UTM links for every affiliate link x every channel**

Example: `https://heygen.com?utm_source=blog&utm_medium=review&utm_campaign=heygen-review`

- [ ] **Step 3: Validate (all UTM links resolve correctly, parameters are consistent)**
- [ ] **Step 4: Save to `output/analytics/utm-map.md`**
- [ ] **Step 5: Commit**

```bash
git add output/analytics/utm-map.md
git commit -m "analytics: UTM tracking map for all affiliate links"
```

---

### Task 25: SEO audit all blog posts

**Files:**
- Read: `skills/analytics/seo-audit/SKILL.md`
- Input: All 8 blog posts from `output/blog/`
- Create: `output/analytics/seo-audit-report.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- audit all 8 blogs across 10 dimensions**
- [ ] **Step 3: Fix any blog posts scoring < 60/100** (threshold per spec error handling)
- [ ] **Step 4: Save report to `output/analytics/seo-audit-report.md`**
- [ ] **Step 5: Commit**

```bash
git add output/analytics/seo-audit-report.md
git commit -m "analytics: SEO audit report for all blog posts"
```

---

### Task 26: Generate A/B test variants

**Files:**
- Read: `skills/analytics/ab-test-generator/SKILL.md`
- Create: `output/analytics/ab-test-plan.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- 3 headline variants per blog, 2 CTA variants per landing page, 3 email subject variants**
- [ ] **Step 3: Validate (variants sufficiently different, testable, each has a hypothesis)**
- [ ] **Step 4: Save and commit**

```bash
git add output/analytics/ab-test-plan.md
git commit -m "analytics: A/B test plan with variants"
```

---

### Task 27: Generate performance report template

**Files:**
- Read: `skills/analytics/performance-report/SKILL.md`
- Create: `output/analytics/performance-report.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- create weekly report template with KPI definitions (EPC, conversion rate, revenue by channel)**
- [ ] **Step 3: Validate (formulas correct, all channels covered)**
- [ ] **Step 4: Save and commit**

```bash
git add output/analytics/performance-report.md
git commit -m "analytics: weekly performance report template"
```

---

### Task 28: Repurpose top content

**Files:**
- Read: `skills/automation/content-repurposer/SKILL.md`
- Input: Top 3 blog posts from `output/blog/`
- Create: `output/scale/repurposed-content/`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- take top 3 blog posts, convert each into 5 pieces (LinkedIn post, Twitter thread, Reddit post, TikTok script, email snippet)**
- [ ] **Step 3: Validate (adapted for each platform, not just copy-paste, FTC disclosure in each)**
- [ ] **Step 4: Save and commit**

```bash
git add output/scale/repurposed-content/
git commit -m "automation: repurposed content from top 3 blogs"
```

---

### Task 29: Write paid ad copy

**Files:**
- Read: `skills/automation/paid-ad-copy-writer/SKILL.md`
- Create: `output/scale/ad-copy/`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- ad copy for top 2 programs across Facebook, Google, TikTok Ads (3 variants each = 18 total)**
- [ ] **Step 3: Validate (platform ad specs followed, character limits respected, CTA clear)**
- [ ] **Step 4: Save and commit**

Note: If no ad budget, save copy for later use. Skip to Task 30.

```bash
git add output/scale/ad-copy/
git commit -m "automation: 18 paid ad copy variants"
```

---

### Task 30: Build email automation blueprint

**Files:**
- Read: `skills/automation/email-automation-builder/SKILL.md`
- Create: `output/email/automation-blueprint/blueprint.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- upgrade drip to branching flow (click → upsell, no click → re-engage, purchase → cross-sell)**
- [ ] **Step 3: Validate (flow logic is correct, no dead ends, each branch has clear trigger)**
- [ ] **Step 4: Save and commit**

```bash
git add output/email/automation-blueprint/
git commit -m "automation: email automation branching blueprint"
```

---

### Task 31: Review program portfolio

**Files:**
- Read: `skills/automation/multi-program-manager/SKILL.md`
- Create: `output/scale/portfolio-strategy.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- analyze which programs to keep, drop, or add based on simulated performance data**
- [ ] **Step 3: Validate (each recommendation has concrete action + target metric)**
- [ ] **Step 4: Save and commit**

```bash
git add output/scale/portfolio-strategy.md
git commit -m "automation: program portfolio strategy"
```

---

### Task 32: Create webinar registration page

**Files:**
- Read: `skills/landing/webinar-registration-page/SKILL.md`
- Create: `output/landing/webinar-registration.html`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- create event registration page promoting top converting program**
- [ ] **Step 3: Validate (mobile responsive, registration form, countdown timer, FTC disclosure)**
- [ ] **Step 4: Save and commit**

```bash
git add output/landing/webinar-registration.html
git commit -m "landing: webinar registration page for top program"
```

---

### Task 33: Run campaign retrospective

**Files:**
- Read: `skills/meta/self-improver/SKILL.md`
- Create: `output/scale/retrospective.md`

- [ ] **Step 1: Read the skill file**
- [ ] **Step 2: Execute -- review all outputs, what worked, what didn't, lessons learned, next month plan**
- [ ] **Step 3: Validate (specific insights, not generic advice; each lesson tied to data)**
- [ ] **Step 4: Save and commit**

```bash
git add output/scale/retrospective.md
git commit -m "meta: campaign retrospective and improvement plan"
```

- [ ] **Step 5: LAYER 4 CHECKPOINT / FINAL REVIEW**

Run `skill-finder` one more time to verify all 32 skills have been exercised:

| Layer | Skills used | Count |
|-------|-------------|-------|
| L1 Intelligence | affiliate-program-search, niche-opportunity-finder, commission-calculator, competitor-spy, funnel-planner | 5 |
| L2 Content | affiliate-blog-builder, comparison-post-writer, listicle-generator, how-to-tutorial-writer, viral-post-writer, twitter-thread-writer, reddit-post-writer, tiktok-script-writer | 8 |
| L3 Deployment | landing-page-creator, product-showcase-page, squeeze-page-builder, bio-link-deployer, email-drip-sequence, social-media-scheduler, github-pages-deployer | 7 |
| L4 Optimize | conversion-tracker, seo-audit, ab-test-generator, performance-report, content-repurposer, paid-ad-copy-writer, email-automation-builder, multi-program-manager, webinar-registration-page, self-improver, skill-finder | 11 |
| Cross-cutting | compliance-checker | 1 |
| **Total** | | **32** |

Final commit:

```bash
git add -A
git commit -m "complete: all 32 skills executed across 4 layers"
```
