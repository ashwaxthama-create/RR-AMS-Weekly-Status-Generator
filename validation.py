import pandas as pd

REQUIRED_SHEETS = {
    "Ticket Register": ["Ticket ID", "Module", "Issue Title", "Priority", "Created Date",
                       "Current Status", "Original ETA", "Current / Revised ETA", "Actual Closure Date"],
    "Ticket History": ["Ticket ID", "Change Date", "Field Changed", "Previous Value", "New Value"],
    "System Health": ["Reporting Week End", "Environment", "Availability %", "Overall Health"],
    "Customer Actions": ["Dependency ID", "Required Action from Customer", "Customer Owner", "Required By", "Current Status"],
    "Achievements": ["Achievement ID", "Month", "Achievement / Delivery", "Business Benefit / Customer Impact"],
    "Initiatives": ["Initiative ID", "Initiative Name", "Current Status"],
    "Team Performance": ["Reporting Month", "Consultant / Team", "Module", "Tickets Closed"],
    "Configuration": []
}

def validate_workbook(file):
    xls = pd.ExcelFile(file)
    errors, warnings, data = [], [], {}
    for sheet, required in REQUIRED_SHEETS.items():
        if sheet not in xls.sheet_names:
            errors.append(f"Missing worksheet: {sheet}")
            continue
        df = pd.read_excel(xls, sheet_name=sheet)
        data[sheet] = df
        missing = [c for c in required if c not in df.columns]
        if missing:
            errors.append(f"{sheet}: missing columns: {', '.join(missing)}")
    if "Ticket Register" in data:
        tickets = data["Ticket Register"]
        if "Ticket ID" in tickets:
            ids = tickets["Ticket ID"].dropna().astype(str)
            if ids.duplicated().any():
                errors.append("Ticket Register contains duplicate Ticket IDs.")
            if tickets["Ticket ID"].isna().any():
                warnings.append("Some ticket rows have no Ticket ID.")
        if "Current Status" in tickets:
            allowed = {"Open","In Progress","Customer Action","On Hold","UAT - In Progress",
                       "In Progress with SAP","Feasibility Check","Completed","Closed","Cancelled"}
            found = set(tickets["Current Status"].dropna().astype(str).str.strip())
            unexpected = sorted(found - allowed)
            if unexpected:
                warnings.append("Unrecognized status values: " + ", ".join(unexpected))
    return {"errors": errors, "warnings": warnings, "data": data}
