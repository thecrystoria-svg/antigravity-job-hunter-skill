# Antigravity Job Hunter Skill — AI Job Search, ATS Resume Audit, LinkedIn Easy Apply & Naukri Automation

> **The first HR-calibrated, zero-guessing AI job hunting skill pack for Antigravity.**  
> Automate **LinkedIn Easy Apply**, **Naukri.com Direct Apply**, **ATS resume & profile scoring (/100)**, **AmbitionBox salary verification**, **HR email extraction**, and **Excel (`.xlsx`) job tracking**—without blind spam-applying or guessing screening questions.

---

## Why Generic Auto-Apply Bots Fail (And Why This Skill Wins)

Most LinkedIn and Naukri automation scripts **blindly mass-apply** to every keyword match, burn your recruiter reputation, select the wrong resume, guess screening questions, and get rate-limited.

| Feature | Generic Auto-Apply Bots | Antigravity Job Hunter Skill |
|---|---|---|
| **Resume & Profile Audit** | None | **Post-login `/100` Scorecard** (ATS, Recruiter Search, Seniority, Metrics) |
| **JD Screening** | Keyword-only spam | **HR-Manager Rubric** (experience, certs, company size, domain fit) |
| **Undisclosed Salaries** | Ignores or applies blindly | **Verifies via AmbitionBox / market bands** before applying |
| **Screening Questions** | Guesses or breaks forms | **Zero-Guessing Policy** — pauses & asks you on unfamiliar questions |
| **Multiple Resumes** | Sends one resume everywhere | **Role-based Resume Routing** + mandatory Review-page PDF check |
| **HR & Recruiter Outreach** | Not captured | **Extracts HR emails, names & LinkedIn profiles** from JDs & Posts |
| **Reporting & Tracking** | Console logs only | **5-Sheet Excel (`.xlsx`) Report** with clickable links & `NEW <24h` flags |
| **Account Safety** | Risks bans / CAPTCHA loops | **Sequential rate-limit guard** + instant pause on login/OTP/CAPTCHA |

---

## Key Capabilities

- **Post-Login Profile & ATS Audit (`/100` Score):** Inspects your live LinkedIn & Naukri profiles, Search Appearances, Recruiter Actions, and uploaded resumes to expose ATS parsing bugs, missing recruiter keywords, and department/keyskill mismatches—without editing your profile unless you ask.
- **LinkedIn Job Search & Fast Easy Apply:** Handles LinkedIn `geoId` city targeting, Remote workplace filters, fresh-tab SPA recovery, multi-resume switching, and sequential Easy Apply submission.
- **Naukri.com Direct Apply & Salary Verification:** Waits for SPA hydration, checks `"Not Disclosed"` salaries against AmbitionBox/Naukri insights, and prevents HTTP `401` chatbot rate limits.
- **HR Email, LinkedIn Posts & External Lead Extraction:** Automatically sweeps LinkedIn **Posts** (`"hiring ... @"`) + JD/Hiring Team cards to capture direct HR emails and recruiter LinkedIn URLs for relevant companies, plus logs External-Apply MNC roles as `External - Pending`.
- **Parallel Multi-Subagent Execution (Low-Token & Fast):** Splits LinkedIn Jobs, Naukri/AmbitionBox, and HR email/post lookups across parallel workers using your selected model (**Gemini 4 Hydrogen (Medium)** recommended, or any available model you choose) so raw DOMs stay out of the main context window, while Python `generate_report.py` builds the `.xlsx` file with near-zero LLM tokens.
- **5-Sheet Excel Report Generator (`generate_report.py`):** Outputs `Summary`, `Applied & Paused`, `External & Queued Leads`, `HR Contacts`, and `Screened Out (HR Filter)` with clickable URLs and color-coded status/recency tags.

---

## How the Autonomous Workflow Runs

```text
1. Onboarding & Resume Audit  ──▶  Asks for resume(s), target/excluded roles, cities, CTC floor & defaults
2. Auto-Open Browser & Login  ──▶  Opens LinkedIn & Naukri; pauses cleanly if login, 2FA, or CAPTCHA appears
3. Post-Login /100 Scorecard  ──▶  Scores ATS compatibility, search visibility, seniority & gives exact fixes
4. HR-Calibrated Job Scan     ──▶  Prioritizes NEW (<24h) jobs, checks full JD + AmbitionBox salary
5. Zero-Guessing Apply        ──▶  Routes matching resume, pauses on unfamiliar questions, extracts HR emails
6. 5-Sheet Excel Report       ──▶  Runs generate_report.py to export clickable .xlsx tracking workbook
```

---

## Quick Installation for Antigravity

### Windows (PowerShell)
```powershell
git clone https://github.com/thecrystoria-svg/antigravity-job-hunter-skill.git "$env:USERPROFILE\.gemini\config\skills\job-hunter-pack"
Copy-Item -Recurse "$env:USERPROFILE\.gemini\config\skills\job-hunter-pack\skills\job-hunter" "$env:USERPROFILE\.gemini\config\skills\job-hunter"
```

### macOS / Linux
```bash
git clone https://github.com/thecrystoria-svg/antigravity-job-hunter-skill.git ~/.gemini/config/skills/job-hunter-pack
cp -r ~/.gemini/config/skills/job-hunter-pack/skills/job-hunter ~/.gemini/config/skills/job-hunter
```

*(Requires Python 3 with `openpyxl` installed for `.xlsx` report generation: `pip install openpyxl`.)*

---

## Example Prompts After Installing

- **Full Onboarding + Audit + Search:**  
  `"Analyze my resume, open LinkedIn and Naukri, score my profile for ATS & recruiter search, and start applying to matching roles."`
- **City-Specific + Company Exclusion + HR Emails:**  
  `"Find jobs only in Udaipur for Bank/NBFC and Chief of Staff roles, skip Bajaj, extract HR emails, Easy Apply fast, and build an Excel report."`
- **Global Remote MNCs:**  
  `"Find remote Chief of Staff, Business Operations, and GRC roles at large foreign MNCs, match my resume per JD, and generate the report."`

---

## Repository Structure

```text
antigravity-job-hunter-skill/
├── README.md
├── .gitignore
└── skills/
    └── job-hunter/
        ├── SKILL.md                          # Main orchestrator: onboarding, post-login /100 audit & routing
        ├── references/
        │   ├── hr-screening-rubric.md        # HR-level JD matching & zero-guessing screening rules
        │   ├── linkedin-playbook.md          # LinkedIn Easy Apply, multi-resume, geoId/Remote & HR extraction
        │   └── naukri-playbook.md            # Naukri chatbot, AmbitionBox salary check & rate-limit safety
        └── scripts/
            └── generate_report.py            # Generates formatted 5-sheet .xlsx report from JSON log
```

---

## Frequently Asked Questions (FAQ)

**Does it bypass CAPTCHAs or LinkedIn/Naukri security checks?**  
No. It pauses immediately whenever login, OTP/2FA, CAPTCHA, or a daily apply limit appears so you remain in full control.

**Will it guess answers to unfamiliar Easy Apply questions?**  
No. Under the **Zero-Guessing Policy**, it only auto-fills defaults you confirmed during onboarding and pauses to ask you before submitting any unfamiliar question.

**Will my resume or personal data be committed to Git?**  
No. `.gitignore` blocks `*.xlsx`, `*.pdf`, `*.docx`, `profile.md`, `job-profile.json`, and all log/output directories.

---

## Recommended GitHub Topics (for Discovery)
`antigravity-skill` · `linkedin-easy-apply` · `naukri-automation` · `ai-job-search` · `ats-resume-checker` · `job-application-tracker` · `hr-outreach` · `browser-agent`
