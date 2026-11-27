# LinkedIn Playbook (Browser Subagent Reference)

## 1. Search & Filter Mechanics
- **Location (`geoId`):** LinkedIn often ignores plain text `location=` query parameters and defaults to the user's profile city. Open the **Location** picker in the UI and type the city to capture its exact `geoId`, or use known IDs.
- **Remote Filter:** LinkedIn strips `f_WT=2` on some search URLs. Use the **Workplace type → Remote** dropdown in the UI to capture the active filter parameter (e.g., `f_SAL=f_SA_id_225001%3A272001`), and verify each card actually says `(Remote)`.
- **Recency:**
  - Past 24 hours: `f_TPR=r86400` -> tag as `NEW (<24h)`
  - Past Week: `f_TPR=r604800` -> tag as `Past Week`
  - Past Month: `f_TPR=r2592000` (use only for smaller cities with low volume)
- **Easy Apply Filter:** `f_AL=true`

## 2. Avoiding React Hydration / Blank Page Bugs
- Reused tabs on LinkedIn `/jobs/search-results/` can hit Minified React Error `#418` (`InteractiveNodes: 0`).
- **Fix:** Open new searches or `/jobs/view/<id>/` pages in a fresh `newPage()` tab and close old tabs once done.
- **Job Cards:** LinkedIn job cards use `role="button"` containers. Click the **left side** of the card (avoid the `Dismiss` X button on the right) and `scrollIntoViewIfNeeded()` to prevent `ELEMENT_OCCLUDED` errors.

## 3. Easy Apply Modal Tips
- **Save Overlay:** If `"Save this application?"` appears on top of page 1, click **Dismiss** (or **Discard** and reopen Easy Apply).
- **Numeric Inputs:** Compensation and Notice Period fields often reject `"10 LPA"` or `"25 days"` with `Invalid input`. If rejected, enter pure numbers (`10` or `1000000`, `30`).
- **Unresponsive Next/Submit Button:** If `locator.click()` on `Next` or `Submit application` does not advance, focus the button and press `Enter`.
- **Mandatory Resume Verification:** On `4/4 Review your application`, always read the selected PDF filename before clicking `Submit application`.

## 4. Extracting HR Emails & Mining LinkedIn Posts
- **Job Card & JD Sweep:** Check the **"Meet the hiring team"** card for recruiter name, title, and LinkedIn profile URL, and regex-scan `"About the job"` for any email addresses (`@company.com`) or phone numbers.
- **LinkedIn Posts Content Sweep:** On every job search batch, also run a LinkedIn **Posts** search (`https://www.linkedin.com/search/results/content/?keywords=<role>%20<city>%20hiring%20%40&datePosted=%22past-week%22`) to capture direct recruiter posts containing HR email IDs for relevant companies (including companies with External-Apply roles).
- **No-Fabrication Rule:** Only record email IDs directly observed in a JD, LinkedIn post, or official company page. If no email is published, record the recruiter's LinkedIn profile URL.
