import pandas as pd

CLOSED = {"Completed", "Closed"}
OPEN_EXCLUSIONS = {"Cancelled"}

def build_analytics(data, cut_off):
    df = data["Ticket Register"].copy()
    df["Created Date"] = pd.to_datetime(df["Created Date"], errors="coerce")
    df["Current / Revised ETA"] = pd.to_datetime(df["Current / Revised ETA"], errors="coerce")
    df["Actual Closure Date"] = pd.to_datetime(df["Actual Closure Date"], errors="coerce")
    df["Current Status"] = df["Current Status"].fillna("").astype(str).str.strip()
    df["Module"] = df["Module"].fillna("Unassigned").astype(str).str.strip()
    closed_mask = df["Current Status"].isin(CLOSED)
    open_mask = ~df["Current Status"].isin(CLOSED | OPEN_EXCLUSIONS)
    cut = pd.Timestamp(cut_off)
    overdue_mask = open_mask & df["Current / Revised ETA"].notna() & (df["Current / Revised ETA"] < cut)
    total = int(df["Ticket ID"].dropna().nunique())
    closed = int(df.loc[closed_mask, "Ticket ID"].nunique())
    opened = int(df.loc[open_mask, "Ticket ID"].nunique())
    overdue = int(df.loc[overdue_mask, "Ticket ID"].nunique())
    turnaround = (df.loc[closed_mask, "Actual Closure Date"] - df.loc[closed_mask, "Created Date"]).dt.days.dropna()
    med = float(turnaround.median()) if len(turnaround) else None
    module_summary = (df.assign(_closed=closed_mask, _open=open_mask, _overdue=overdue_mask)
        .groupby("Module", dropna=False)
        .agg(Total=("Ticket ID","nunique"), Closed=("_closed","sum"), Open=("_open","sum"), Overdue=("_overdue","sum"))
        .reset_index())
    module_summary["Resolved %"] = (module_summary["Closed"] / module_summary["Total"].replace(0, pd.NA) * 100).round(1)
    return {"total": total, "closed": closed, "open": opened, "overdue": overdue,
            "resolved_pct": round(closed / total * 100, 1) if total else 0,
            "median_turnaround": med, "module_summary": module_summary, "tickets": df}
