# Agent Pipeline Orchestration — Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Wire 20 Agency agents + 32 Affitor skills into 5 operational pipelines with weekly cadence, handoff formats, and deploy automation.

**Architecture:** 5 pipelines (Content, Distribution, Conversion, Analytics, Growth) orchestrated through a central workflow rule. Each pipeline is a sequence of agent invocations + skill executions with defined I/O. Automation via `build.py` + Vercel CLI.

**Tech Stack:** Cursor rules (.mdc), Affitor skills (SKILL.md), Python (build.py), Vercel CLI, Git/GitHub

**Spec:** `docs/superpowers/specs/2026-03-18-agent-pipeline-orchestration-design.md`

---

## File Structure

| File | Purpose |
|------|---------|
| `.cursor/rules/project-workflow.mdc` | Master orchestration rule (update with pipeline commands) |
| `build.py` | Static site builder — make dynamic slug registration |
| `scripts/pipeline.py` | New: Pipeline runner with handoff format generation |
| `output/handoffs/` | New: Pipeline handoff JSON files |
| `.cursor/rules/*.mdc` | 20 agent rules (already installed) |
| `skills/*/SKILL.md` | 32 Affitor skills (already installed) |

---

## Task 1: Make build.py Dynamic

**Files:**
- Modify: `build.py`

- [ ] **Step 1: Read existing build.py**

Read `d:\CODE\cuto\build.py` to understand the hardcoded `BLOG_SLUGS` and `LANDING_MAP` dictionaries.

- [ ] **Step 2: Replace hardcoded dicts with auto-discovery**

Replace `BLOG_SLUGS` dict with filesystem scan:
```python
def discover_blog_slugs():
    """Auto-discover blog posts from output/blog/ markdown files."""
    slugs = {}
    blog_dir = OUTPUT / "blog"
    if not blog_dir.exists():
        return slugs
    for md_file in sorted(blog_dir.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        meta, _ = parse_frontmatter(text)
        slug = meta.get("slug", md_file.stem)
        slugs[md_file.name] = (slug, meta.get("format", "article"), "#818cf8")
    return slugs
```

Replace `LANDING_MAP` with filesystem scan:
```python
def discover_landing_pages():
    """Auto-discover landing pages from output/landing/ HTML files."""
    pages = {}
    landing_dir = OUTPUT / "landing"
    if not landing_dir.exists():
        return pages
    for html_file in sorted(landing_dir.glob("*.html")):
        name_map = {
            "program-1": "vidnoz", "program-2": "copyai", "program-3": "framer",
            "showcase-1": "vidnoz-showcase", "showcase-2": "copyai-showcase",
            "squeeze-lead-capture": "lead-capture"
        }
        slug = name_map.get(html_file.stem, html_file.stem)
        pages[html_file.name] = slug
    return pages
```

- [ ] **Step 3: Update main() to use discovery functions**

```python
def main():
    print("Building site (v3 - dynamic discovery)...")
    SITE.mkdir(parents=True, exist_ok=True)
    blog_slugs = discover_blog_slugs()
    landing_map = discover_landing_pages()
    # pass these to build functions instead of globals
```

- [ ] **Step 4: Test build still works**

Run: `python build.py`
Expected: Same 22+ HTML files generated, no errors.

- [ ] **Step 5: Commit**

```bash
git add build.py
git commit -m "feat: dynamic slug discovery in build.py - no more hardcoded dicts"
```

---

## Task 2: Create Pipeline Runner Script

**Files:**
- Create: `scripts/pipeline.py`
- Create: `output/handoffs/` directory

- [ ] **Step 1: Create handoffs directory**

```bash
mkdir output/handoffs
```

- [ ] **Step 2: Write pipeline runner**

```python
"""Pipeline runner — generates handoff records between pipelines."""
import json
from datetime import date
from pathlib import Path

HANDOFFS = Path(__file__).parent.parent / "output" / "handoffs"

def create_p1_handoff(slug, title, keyword, programs, path):
    """P1→P2: Content published, ready for distribution."""
    record = {
        "pipeline": "P1→P2",
        "slug": slug,
        "title": title,
        "target_keyword": keyword,
        "programs": programs,
        "path": path,
        "published": str(date.today()),
        "status": "ready_for_distribution"
    }
    dest = HANDOFFS / f"p1-{slug}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest

def create_p2_handoff(source_slug, platform, posts_count, utm_campaign, dates):
    """P2→P4: Social posts scheduled, ready for tracking."""
    record = {
        "pipeline": "P2→P4",
        "source_slug": source_slug,
        "platform": platform,
        "posts_count": posts_count,
        "utm_campaign": utm_campaign,
        "scheduled_dates": dates,
        "status": "scheduled"
    }
    dest = HANDOFFS / f"p2-{source_slug}-{platform}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest

def create_p4_action(action, target, reason, priority, pipeline):
    """P4→P1/P3/P5: Analytics insight, action required."""
    record = {
        "pipeline": f"P4→{pipeline}",
        "action": action,
        "target": target,
        "reason": reason,
        "priority": priority,
        "assigned_pipeline": pipeline,
        "created": str(date.today()),
        "status": "pending"
    }
    dest = HANDOFFS / f"p4-{action}-{target}.json"
    dest.write_text(json.dumps(record, indent=2))
    return dest

def get_pending_handoffs(pipeline_prefix):
    """Get all pending handoffs for a pipeline."""
    results = []
    for f in sorted(HANDOFFS.glob(f"{pipeline_prefix}-*.json")):
        data = json.loads(f.read_text())
        if data.get("status") != "completed":
            results.append((f, data))
    return results

if __name__ == "__main__":
    import sys
    HANDOFFS.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python scripts/pipeline.py list")
        print("  python scripts/pipeline.py create-p1 <slug> <title> <keyword> <programs> <path>")
        print("  python scripts/pipeline.py create-p2 <source_slug> <platform> <count> <utm> <dates>")
        print("  python scripts/pipeline.py create-p4 <action> <target> <reason> <priority> <pipeline>")
        print("  python scripts/pipeline.py pending <p1|p2|p4>")
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "list":
        for f in sorted(HANDOFFS.glob("*.json")):
            data = json.loads(f.read_text())
            print(f"{f.name}: {data.get('pipeline')} | {data.get('status')}")
    elif cmd == "create-p1" and len(sys.argv) >= 7:
        dest = create_p1_handoff(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5].split(","), sys.argv[6])
        print(f"Created: {dest}")
    elif cmd == "create-p2" and len(sys.argv) >= 7:
        dest = create_p2_handoff(sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6].split(","))
        print(f"Created: {dest}")
    elif cmd == "create-p4" and len(sys.argv) >= 7:
        dest = create_p4_action(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        print(f"Created: {dest}")
    elif cmd == "pending" and len(sys.argv) >= 3:
        for f, data in get_pending_handoffs(sys.argv[2]):
            print(f"  {f.name}: {data.get('target', data.get('slug', '?'))}")
    else:
        print(f"Unknown command or missing args: {cmd}")
```

- [ ] **Step 3: Test pipeline runner**

Run: `python scripts/pipeline.py list`
Expected: Empty list (no handoffs yet) or lists existing ones.

- [ ] **Step 4: Commit**

```bash
git add scripts/pipeline.py output/handoffs/
git commit -m "feat: pipeline handoff system for P1→P2→P4 data flow"
```

---

## Task 3: Create P1 Content Factory Workflow Rule

**Files:**
- Modify: `.cursor/rules/project-workflow.mdc`

- [ ] **Step 1: Add P1 detailed workflow to project-workflow.mdc**

Add this section to the existing `project-workflow.mdc` file, after the Quick Commands section:

```markdown
## Pipeline 1: Content Factory (Tue-Wed)

### Step-by-step execution:

**Tuesday — Research + Draft**
1. Run `skill: skill-finder` to confirm which content skill to use
2. `@trend-researcher` — identify keyword opportunity or new AI tool
3. Run `skill: affiliate-program-search` — get live program data from API
4. Run `skill: competitor-spy` — analyze content gaps
5. Choose content type and run corresponding skill:
   - Review: `skill: affiliate-blog-builder`
   - Comparison: `skill: comparison-post-writer`
   - Tutorial: `skill: how-to-tutorial-writer`
   - Listicle: `skill: listicle-generator`
6. `@content-creator` — polish copy, ensure editorial voice
7. `@seo-specialist` — optimize for target keyword
8. Save to `output/blog/[slug].md`

**Wednesday — Publish**
1. `@frontend-developer` — build HTML page at `site/blog/[slug]/index.html`
2. `@code-reviewer` — quality check HTML
3. `@performance-benchmarker` — verify Core Web Vitals
4. Update `build.py` if needed, run `python build.py`
5. Deploy: `npx vercel --token $VERCEL_TOKEN --yes --prod --scope nammetask-5019s-projects`
6. Fallback if Vercel fails: read and execute `skills/distribution/github-pages-deployer/SKILL.md`
7. Create handoff: `python scripts/pipeline.py create-p1 [slug] [title] [keyword] [programs] [path]`
```

- [ ] **Step 2: Commit**

```bash
git add .cursor/rules/project-workflow.mdc
git commit -m "docs: add P1 Content Factory detailed workflow"
```

---

## Task 4: Create P2 Distribution Engine Workflow Rule

**Files:**
- Modify: `.cursor/rules/project-workflow.mdc`

- [ ] **Step 1: Add P2 detailed workflow**

```markdown
## Pipeline 2: Distribution Engine (Thu)

### Step-by-step execution:

1. Check pending P1 handoffs: `python scripts/pipeline.py p1`
2. For each pending post:
   a. Run `skill: content-repurposer` — generate 5 platform variants
   b. `@social-media-strategist` — plan distribution strategy
3. Execute platforms in parallel:
   - `@linkedin-content-creator` + `skill: viral-post-writer` → 1-2 LinkedIn posts
   - `@twitter-engager` + `skill: twitter-thread-writer` → 1 Twitter thread
   - `@reddit-community-builder` + `skill: reddit-post-writer` → 1 Reddit post
   - `@tiktok-strategist` + `skill: tiktok-script-writer` → 1 TikTok script
4. Run `skill: social-media-scheduler` — update content calendar
5. Create P2 handoffs for each platform: `python scripts/pipeline.py p2`
6. Save all outputs to `output/social/[platform]/`
```

- [ ] **Step 2: Commit**

```bash
git add .cursor/rules/project-workflow.mdc
git commit -m "docs: add P2 Distribution Engine detailed workflow"
```

---

## Task 5: Create P3 Conversion Machine Workflow Rule

**Files:**
- Modify: `.cursor/rules/project-workflow.mdc`

- [ ] **Step 1: Add P3 detailed workflow**

```markdown
## Pipeline 3: Conversion Machine (Fri)

### Step-by-step execution:

**Landing Page Optimization:**
1. `@ui-designer` — review current landing pages for conversion issues
2. Run `skill: landing-page-creator` or `skill: product-showcase-page` — create/update pages
3. Run `skill: squeeze-page-builder` — create/update lead capture pages

**Nurture Optimization:**
4. `@content-creator` — review/update email copy
5. Run `skill: email-drip-sequence` — refresh email sequences
6. Run `skill: email-automation-builder` — update branching logic
7. `@ui-designer` + `skill: webinar-registration-page` — update webinar page

**A/B Testing + Ads:**
8. `@experiment-tracker` — design new A/B test
9. Run `skill: ab-test-generator` — generate test variants
10. `@ad-creative-strategist` + `skill: paid-ad-copy-writer` — create/refresh ad copy
11. Deploy updates: `python build.py && npx vercel --prod`
```

- [ ] **Step 2: Commit**

```bash
git add .cursor/rules/project-workflow.mdc
git commit -m "docs: add P3 Conversion Machine detailed workflow"
```

---

## Task 6: Create P4 Analytics Workflow Rule

**Files:**
- Modify: `.cursor/rules/project-workflow.mdc`

- [ ] **Step 1: Add P4 detailed workflow**

```markdown
## Pipeline 4: Analytics & Intelligence (Mon)

### Step-by-step execution:

**Track:**
1. Run `skill: conversion-tracker` — update UTM link map for any new content
2. `@analytics-reporter` — pull weekly KPI dashboard

**Diagnose:**
3. Run `skill: seo-audit` — audit all blog posts, flag any scoring < 60/100
4. Run `skill: performance-report` — weekly revenue attribution report
5. `@performance-benchmarker` — Core Web Vitals check

**Act:**
6. `@growth-hacker` — identify growth experiments from data
7. Run `skill: multi-program-manager` — rebalance program portfolio
8. `@legal-compliance-checker` + `skill: compliance-checker` — FTC audit
9. Create P4 action handoffs for P1/P3/P5: `python scripts/pipeline.py p4`
```

- [ ] **Step 2: Commit**

```bash
git add .cursor/rules/project-workflow.mdc
git commit -m "docs: add P4 Analytics & Intelligence detailed workflow"
```

---

## Task 7: Create P5 Growth Sprint Workflow Rule

**Files:**
- Modify: `.cursor/rules/project-workflow.mdc`

- [ ] **Step 1: Add P5 detailed workflow**

```markdown
## Pipeline 5: Strategic Growth (Monthly — 1st Monday)

### Step-by-step execution:

**Discover:**
1. `@trend-researcher` — scan for new AI tools with affiliate programs
2. Run `skill: affiliate-program-search` — evaluate new programs via API
3. Run `skill: commission-calculator` — project revenue for new programs

**Authority:**
4. `@brand-guardian` — audit brand voice across all content
5. `@ai-citation-strategist` — optimize top posts for AI search citation
6. Run `skill: bio-link-deployer` — update link hub with new content

**Scale:**
7. Run `skill: funnel-planner` — update 12-week roadmap
8. Run `skill: self-improver` — monthly retrospective
9. Run `skill: skill-finder` — audit which skills are underused
10. `@agents-orchestrator` — re-prioritize agent assignments for next month
```

- [ ] **Step 2: Commit**

```bash
git add .cursor/rules/project-workflow.mdc
git commit -m "docs: add P5 Strategic Growth monthly workflow"
```

---

## Task 8: Run Week 1 — Execute P1 (First New Blog Post)

**Files:**
- Create: `output/blog/[new-slug].md`
- Create: `site/blog/[new-slug]/index.html`
- Create: `output/handoffs/p1-[new-slug].json`

- [ ] **Step 1: Research phase**

Invoke: `@trend-researcher What AI tools launched or updated this month that have affiliate programs?`

- [ ] **Step 1b: Niche validation**

Read and execute `skills/research/niche-opportunity-finder/SKILL.md` to validate the sub-niche opportunity.

- [ ] **Step 2: Pick topic and run affiliate-program-search skill**

Read `skills/research/affiliate-program-search/SKILL.md` and execute for the chosen tool.

- [ ] **Step 3: Run content creation skill**

Based on topic type, read and execute the appropriate skill:
- `skills/blog/affiliate-blog-builder/SKILL.md` for reviews
- `skills/blog/comparison-post-writer/SKILL.md` for comparisons
- `skills/blog/how-to-tutorial-writer/SKILL.md` for tutorials
- `skills/blog/listicle-generator/SKILL.md` for listicles

Save output to `output/blog/[slug].md`

- [ ] **Step 4: SEO optimize**

Invoke: `@seo-specialist Optimize this post for target keyword "[keyword]"`

- [ ] **Step 5: Build and publish**

```bash
python build.py
npx vercel --token $VERCEL_TOKEN --yes --prod --scope nammetask-5019s-projects
```

- [ ] **Step 6: Create P1 handoff**

```bash
python scripts/pipeline.py create-p1 [slug] "[title]" "[keyword]" [program] site/blog/[slug]/index.html
```

- [ ] **Step 7: Commit**

```bash
cd site && git add -A && git commit -m "content: add [title] blog post" && git push origin main
```

---

## Task 9: Run Week 1 — Execute P2 (Distribute First Post)

**Files:**
- Create: `output/social/linkedin/[batch].md`
- Create: `output/social/twitter/[batch].md`
- Create: `output/social/reddit/[batch].md`
- Create: `output/social/tiktok/[batch].md`

- [ ] **Step 1: Check P1 handoffs**

```bash
python scripts/pipeline.py p1
```

- [ ] **Step 2: Repurpose content**

Read and execute `skills/automation/content-repurposer/SKILL.md` for the new post.

- [ ] **Step 3: Generate platform-specific content (parallel)**

Execute 4 skills in parallel:
- `skills/content/viral-post-writer/SKILL.md` → LinkedIn
- `skills/content/twitter-thread-writer/SKILL.md` → Twitter
- `skills/content/reddit-post-writer/SKILL.md` → Reddit
- `skills/content/tiktok-script-writer/SKILL.md` → TikTok

- [ ] **Step 4: Schedule**

Read and execute `skills/distribution/social-media-scheduler/SKILL.md`

- [ ] **Step 5: Commit**

```bash
git add output/social/ output/calendar/ output/handoffs/
git commit -m "content: distribute [slug] across 4 platforms"
```

---

## Task 10: Run Week 1 — Execute P4 (First Analytics Report)

**Files:**
- Update: `output/analytics/performance-report.md`
- Update: `output/analytics/seo-audit-report.md`

- [ ] **Step 1: Run analytics skills**

Execute:
- `skills/analytics/performance-report/SKILL.md`
- `skills/analytics/seo-audit/SKILL.md`
- `skills/analytics/conversion-tracker/SKILL.md`

- [ ] **Step 2: Invoke analytics agent**

`@analytics-reporter Summarize this week's KPI data from output/analytics/`

- [ ] **Step 3: Create action handoffs**

`@growth-hacker Based on this week's data, what are the top 3 actions for next week?`

```bash
python scripts/pipeline.py p4
```

- [ ] **Step 4: Commit**

```bash
git add output/analytics/ output/handoffs/
git commit -m "analytics: week 1 performance report + action items"
```

---

## Verification Checklist

After completing all tasks:

- [ ] `build.py` auto-discovers blog posts and landing pages (no hardcoded slugs)
- [ ] `scripts/pipeline.py` creates/reads handoff JSON files
- [ ] `.cursor/rules/project-workflow.mdc` has detailed workflows for all 5 pipelines
- [ ] All 20 agents are referenced in at least one pipeline workflow
- [ ] All 32 skills are referenced in at least one pipeline workflow
- [ ] Week 1 cycle completed: P1 (new post) → P2 (distributed) → P4 (measured)
- [ ] Site rebuilt and deployed to Vercel with new content
