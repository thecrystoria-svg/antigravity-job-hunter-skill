---
name: job-hunter
description: >-
  Autonomous, HR-calibrated job search, resume audit, and application workflow
  for LinkedIn and Naukri.com. Use when the user wants to analyze their resume,
  find matching jobs by location/salary/company size, auto-apply via Easy Apply
  or Naukri Direct Apply without guessing screening questions, extract HR emails,
  and generate a structured Excel report.
---

# Job Hunter (Antigravity Skill)

An end-to-end, zero-guessing job search and application orchestrator for **LinkedIn** and **Naukri.com**.

Before running any browser automation, read:
- `references/hr-screening-rubric.md` (mandatory JD fit & zero-guessing rules)
- `references/linkedin-playbook.md` (when using LinkedIn)
- `references/naukri-playbook.md` (when using Naukri.com)

---

## Phase 1: Mandatory Onboarding & Resume Analysis (Run First!)

Do **NOT** open job boards or apply to anything until you have completed onboarding and saved/confirmed the user's profile.

### Step 1 — Request & Audit the User's Resume
1. Ask the user to provide their resume (local PDF/DOCX path, pasted text, or tell you it is already uploaded on Naukri/LinkedIn so you can inspect it read-only).
2. If the user has **multiple resumes** (e.g., one for *Chief of Staff / Operations* and one for *Credit / Finance*), ask for all of them and record which role types map to which resume.
3. Deliver a **factual, no-sugar-coating Resume & Profile Audit**:
   - Exact years of experience, domain strengths, and certifications actually held vs. missing.
   - Formatting/ATS issues (e.g., 2-page overflow, missing metrics, conflicting keywords).
   - **Rule:** Never alter or overwrite the user's uploaded resume unless explicitly asked.

### Step 2 — Ask Onboarding Questions (Skip Only What User Already Stated)
Ask the user concisely for any missing items from this checklist:
1. **Target Roles & Exclusions:** Exact titles/domains to target AND roles/domains to exclude (e.g., "exclude pure field sales", "exclude credit underwriting").
2. **Locations & Work Mode:** Target cities, Remote (India vs Global/Foreign MNCs), Hybrid/On-site.
3. **Compensation Floor:** Minimum CTC (e.g., `12 LPA`). Confirm whether to verify `"Not Disclosed"` salaries via AmbitionBox/market benchmarks before applying.
4. **Company Filter:** Large MNCs / established corporates only, or startups too? Any **blocked companies** (e.g., "Do not apply to Bajaj")?
5. **Truthful Screening Defaults (used on Easy Apply / Naukri chatbots):**
   - Total Experience (years/months)
   - Current CTC & Expected CTC
   - Official Notice Period (in days) & earliest joining date
   - Willingness to relocate / work from office
   - Team management experience (Yes/No)
6. **Execution Mode:** Analyze-only shortlist first, or fast Easy Apply / Direct Apply on strong matches?

Save confirmed answers in a local scratch/profile note (`profile.md`) for the session.

---

## Phase 2: Browser Session, Login & Post-Login Profile/Resume Audit

1. Delegate browser work to the `browser` subagent (never use `curl` or headless scripts to scrape LinkedIn/Naukri).
2. **Auth Check:** Navigate to `https://www.linkedin.com/feed/` and/or `https://www.naukri.com/mnjuser/homepage`.
   - If redirected to a login screen or asked for OTP/2FA, **STOP immediately** and ask the user to sign in inside the browser pane.
   - If a **CAPTCHA / anti-bot challenge** appears, **STOP immediately** and report it. Never bypass CAPTCHAs.
3. **Post-Login Full Profile & Resume Audit (Mandatory Before Applying):**
   Once signed in, perform a read-only inspection of the user's live **LinkedIn** and/or **Naukri** profile (headline, summary, key skills, employment bullets, completion %, uploaded resume(s), and Naukri Search Appearances / Recruiter Actions / 7-day apply match) and deliver a **scored, no-sugar-coating audit**:
   - **Scorecard (`/100`):** Rate **ATS Compatibility**, **Recruiter Search / Keyword Visibility**, **Role & Seniority Alignment**, and **Impact / Metrics**, plus an **Overall Score**.
   - **ATS Issues:** Flag formatting/parsing risks (multi-page overflow, tables/columns, broken hyphenation, generic headers, non-ATS file naming).
   - **Search & Visibility Issues:** Flag missing recruiter keywords, headline vs. target-role mismatch, Naukri Industry/Department/Keyskills mismatches, or conflicting signals (e.g., credit tags when targeting non-credit roles).
   - **Concrete Suggestions:** Give specific, copy-ready improvements (headline, top skills, bullet metrics) — **never modify** the user's live profile or uploaded resume unless they explicitly tell you to.
4. **Rate-Limit Guard:** Process applications sequentially (never open multiple apply modals/chatbots simultaneously). Stop immediately if a daily apply limit or HTTP 401/429 appears.

---

## Phase 3: Parallel Multi-Subagent Execution & Low-Token Mode

To run faster while keeping token usage low, split independent work across parallel subagents using the **user's selected model** (currently **Gemini 4 Hydrogen (Medium)** is recommended, or any available model the user chooses) so raw page DOMs never bloat the Lead Agent's context:

1. **Worker A (`browser`) — LinkedIn Jobs & Easy Apply:** Runs `Past 24h` / `Past Week` job searches, reads full JDs, executes sequential Easy Apply, and captures Hiring Team profiles + JD emails.
2. **Worker B (`browser`) — Naukri.com & AmbitionBox (when Naukri is enabled):** Runs on a separate origin (`naukri.com` / `ambitionbox.com`) in parallel with Worker A with zero LinkedIn tab collision.
3. **Worker C (HR Email & Post Miner):** Searches LinkedIn **Posts** (`"hiring" <role> <city> "@"` / `"<company>" "hr" OR "talent" "@"`) and public company pages for HR email IDs of every matching/relevant company—especially External-Pending companies. Never fabricate unverified emails; if no public email exists, log the recruiter's LinkedIn profile URL.
   - *Note:* Avoid running two `browser` subagents aggressively on the same domain (`linkedin.com`) at the exact same second to prevent tab collisions or rate-limits; run LinkedIn Posts mining either via `search_web` in parallel or immediately after/between Job batches.
4. **Lead Agent (Orchestrator):** Holds only compact JSON summaries, enforces the **Zero-Guessing Pause**, and runs `scripts/generate_report.py` to build the `.xlsx` workbook.

### Deep HR-Calibrated Search & Apply Rules

For every candidate job:
1. **Prioritize Recency:** Search `Past 24 hours` first, then `Past Week` (expand to `Past Month` only for smaller tier-2 cities). Flag `<24h` postings as `NEW (<24h)`.
2. **Think Like an HR Manager** (see `references/hr-screening-rubric.md`):
   - Open and read the **entire JD** (including Qualifications/Requirements tail).
   - Reject if experience gap > 2 years, mandatory certifications are missing (e.g., CISA, CISSP, CA, PMP when strictly required), company size violates user preference, or salary < user floor.
   - If salary is `"Not Disclosed"`, check AmbitionBox/company band before applying.
3. **Select the Right Resume:** When applying on LinkedIn/Naukri, verify on the **Review** step that the exact intended resume is selected (LinkedIn carries over the last-used resume across applications).
4. **Zero-Guessing Screening Rule:**
   - Answer only questions explicitly covered by the user's confirmed `profile.md` defaults.
   - If **any unfamiliar or domain-specific question** appears, **PAUSE immediately** (do not guess, do not submit), report the exact question(s) and job details to the user, and wait for their answer.
5. **Auto-Capture Posts, HR Emails & External Leads:**
   - On every search, capture any HR/recruiter name, email address, phone number, or LinkedIn profile URL from the JD, Hiring Team card, and LinkedIn Posts.
   - Log strong-fit External-Apply jobs as `External - Pending` with direct URLs and extracted HR emails for direct outreach.

---

## Phase 4: Mandatory Structured Excel Reporting

Whenever the user asks for a report, pauses, or completes a batch:
1. Compile the structured JSON log of all evaluated jobs (`applied`, `paused`, `external_pending`, `queued`, `hr_contacts`, `screened_out`).
2. Run `scripts/generate_report.py` to produce a formatted multi-sheet `.xlsx` workbook with clickable job hyperlinks, recency highlights, and transparent exclusion reasons.
3. Verify the generated `.xlsx` file exists and print sheet row counts before sharing the file path and clickable link with the user.
