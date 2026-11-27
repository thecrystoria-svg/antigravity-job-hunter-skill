# Naukri.com Playbook (Browser Subagent Reference)

## 1. Profile & Resume Inspection
- Profile URL: `https://www.naukri.com/mnjuser/profile`
- Dashboard Metrics URL: `https://www.naukri.com/mnjuser/homepage` (Search Appearances, Recruiter Actions, 7-day apply match).
- Wait for `networkidle` or the user's name to become visible (Naukri is an SPA that shows skeleton loaders on `domcontentloaded`).

## 2. Salary Verification for "Not Disclosed" Postings
- Most large MNC postings on Naukri hide CTC (`Not Disclosed`).
- Before applying to any `"Not Disclosed"` role:
  1. Check Naukri's built-in salary insights or search **AmbitionBox** (`ambitionbox.com/salaries/<company>-salaries/<role>`) for that exact company + role + experience band.
  2. Apply **only** if the verified typical range meets the user's minimum CTC floor.
  3. If AmbitionBox presents a CAPTCHA, **STOP**—do not bypass; mark the job as `Pending Salary Check` instead.

## 3. Sequential Chatbot Handling (Prevent HTTP 401)
- Naukri Direct Apply often opens a right-side **Apply Chatbot** asking CTC, Notice Period, Experience, and Location questions.
- **Never** open multiple chatbots in parallel—this triggers Naukri HTTP `401` rate-limiting.
- Process one application completely (with a 1–2s pause between jobs) before opening the next.
- If a job redirects to an external company career site, log it as `External - Pending` with its URL and salary check status rather than abandoning tracking.
