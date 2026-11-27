#!/usr/bin/env python3
"""Generate a formatted multi-sheet Excel (.xlsx) job-hunt report from a JSON file."""

import argparse
import json
import os
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
APPLIED_FILL = PatternFill("solid", fgColor="E2EFDA")
PAUSED_FILL = PatternFill("solid", fgColor="FFF2CC")
NEW_FILL = PatternFill("solid", fgColor="FCE4D6")
LINK_FONT = Font(color="0563C1", underline="single")
BOLD_FONT = Font(bold=True)
THIN = Side(border_style="thin", color="D9D9D9")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_table(ws, headers, rows, widths, url_col=None, status_col=None, recent_col=None):
    ws.append(headers)
    for c in range(1, len(headers) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = BORDER
    ws.row_dimensions[1].height = 28

    for r_idx, row in enumerate(rows, start=2):
        ws.append(row)
        for c_idx in range(1, len(headers) + 1):
            cell = ws.cell(row=r_idx, column=c_idx)
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            cell.border = BORDER
            val = str(cell.value or "")
            if url_col and c_idx == url_col and val.startswith("http"):
                cell.hyperlink = val
                cell.font = LINK_FONT
            if status_col and c_idx == status_col:
                if "Applied" in val and "Pre" not in val:
                    cell.fill = APPLIED_FILL
                    cell.font = BOLD_FONT
                elif any(k in val for k in ("Paused", "Stopped", "Pending")):
                    cell.fill = PAUSED_FILL
                    cell.font = BOLD_FONT
            if recent_col and c_idx == recent_col and "NEW" in val:
                cell.fill = NEW_FILL
                cell.font = BOLD_FONT

    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{max(len(rows) + 1, 2)}"


def build_report(data: dict, out_path: str) -> dict:
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    wb = openpyxl.Workbook()

    # 1. Summary
    ws_sum = wb.active
    ws_sum.title = "Summary"
    applied = data.get("applied", [])
    leads = data.get("leads", [])
    hrs = data.get("hr_contacts", [])
    skipped = data.get("screened_out", [])
    summary_rows = [
        [data.get("title", "Job Hunt Report"), ""],
        ["Metric", "Count / Details"],
        ["Applied / Paused Jobs", len(applied)],
        ["External / Queued / Pre-Applied Leads", len(leads)],
        ["HR Contacts & Emails Extracted", len(hrs)],
        ["Screened Out (HR Filter)", len(skipped)],
    ]
    for r_idx, row in enumerate(summary_rows, start=1):
        ws_sum.append(row)
        for c in (1, 2):
            cell = ws_sum.cell(row=r_idx, column=c)
            cell.border = BORDER
            if r_idx in (1, 2):
                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
            elif c == 1:
                cell.font = BOLD_FONT
    ws_sum.column_dimensions["A"].width = 42
    ws_sum.column_dimensions["B"].width = 50

    # 2. Applied & Paused
    ws_app = wb.create_sheet("Applied & Paused")
    app_headers = ["#", "Job Title", "Company", "Location", "Posted", "Recent?", "Apply Type", "Status", "Resume Used", "Salary", "HR Contact", "Job URL", "Notes"]
    app_rows = [
        [i + 1, j.get("title", ""), j.get("company", ""), j.get("location", ""), j.get("posted", ""),
         "NEW (<24h)" if j.get("is_new") else j.get("recency", ""), j.get("apply_type", ""), j.get("status", ""),
         j.get("resume", ""), j.get("salary", "Not Disclosed"), j.get("hr_contact", "-"), j.get("url", ""), j.get("notes", "")]
        for i, j in enumerate(applied)
    ]
    style_table(ws_app, app_headers, app_rows, [5, 32, 24, 20, 12, 14, 12, 18, 30, 15, 32, 44, 44], url_col=12, status_col=8, recent_col=6)

    # 3. External & Queued Leads
    ws_leads = wb.create_sheet("External & Queued Leads")
    lead_headers = ["#", "Job Title", "Company", "Location", "Posted", "Recent?", "Apply Type", "Status", "Recommended Resume", "Salary", "HR Contact", "Job URL", "Notes"]
    lead_rows = [
        [i + 1, j.get("title", ""), j.get("company", ""), j.get("location", ""), j.get("posted", ""),
         "NEW (<24h)" if j.get("is_new") else j.get("recency", ""), j.get("apply_type", ""), j.get("status", ""),
         j.get("resume", ""), j.get("salary", "Not Disclosed"), j.get("hr_contact", "-"), j.get("url", ""), j.get("notes", "")]
        for i, j in enumerate(leads)
    ]
    style_table(ws_leads, lead_headers, lead_rows, [5, 32, 24, 20, 12, 14, 12, 20, 24, 15, 32, 44, 44], url_col=12, status_col=8, recent_col=6)

    # 4. HR Contacts
    ws_hr = wb.create_sheet("HR Contacts")
    hr_headers = ["#", "Company", "Contact Name", "Email / Profile", "Role / Context"]
    hr_rows = [
        [i + 1, h.get("company", ""), h.get("name", ""), h.get("contact", ""), h.get("context", "")]
        for i, h in enumerate(hrs)
    ]
    style_table(ws_hr, hr_headers, hr_rows, [5, 26, 26, 42, 46], url_col=4)

    # 5. Screened Out
    ws_skip = wb.create_sheet("Screened Out (HR Filter)")
    skip_headers = ["#", "Job Title", "Company", "Location", "Job URL", "Exclusion Reason"]
    skip_rows = [
        [i + 1, s.get("title", ""), s.get("company", ""), s.get("location", ""), s.get("url", ""), s.get("reason", "")]
        for i, s in enumerate(skipped)
    ]
    style_table(ws_skip, skip_headers, skip_rows, [5, 32, 24, 20, 44, 48], url_col=5)

    wb.save(out_path)
    return {s: wb[s].max_row for s in wb.sheetnames}


def main():
    parser = argparse.ArgumentParser(description="Generate job-hunt Excel report from JSON.")
    parser.add_argument("--input", required=True, help="Path to input JSON log")
    parser.add_argument("--output", required=True, help="Path to output .xlsx file")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    counts = build_report(data, args.output)
    print(f"SAVED: {args.output} | sheets={counts}")


if __name__ == "__main__":
    main()
