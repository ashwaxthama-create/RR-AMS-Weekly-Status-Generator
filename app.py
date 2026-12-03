import streamlit as st
from rr_ams.validation import validate_workbook
from rr_ams.analytics import build_analytics
from rr_ams.ppt_generator import generate_report

st.set_page_config(page_title="RR | AMS Status Generator", page_icon="📊", layout="wide")
st.title("RR | AMS Weekly Status Generator")
st.caption("From Configuration to Clarity — turn structured AMS data into customer-ready reporting.")

with st.sidebar:
    st.header("Report settings")
    week_end = st.date_input("Reporting cut-off date")
    st.info("Upload the RR Excel source workbook and your editable PowerPoint template.")

excel_file = st.file_uploader("1. Upload AMS source workbook (.xlsx)", type=["xlsx"])
ppt_file = st.file_uploader("2. Upload PowerPoint template (.pptx)", type=["pptx"])

if excel_file:
    try:
        report = validate_workbook(excel_file)
        st.success("Workbook opened.")
        if report["errors"]:
            st.error("Resolve these issues before generating the report:")
            for err in report["errors"]:
                st.write(f"• {err}")
        if report["warnings"]:
            st.warning("Data quality warnings")
            for warning in report["warnings"]:
                st.write(f"• {warning}")
        if not report["errors"]:
            analytics = build_analytics(report["data"], week_end)
            st.subheader("Data preview")
            c1,c2,c3,c4 = st.columns(4)
            c1.metric("Tickets", analytics["total"])
            c2.metric("Closed", analytics["closed"])
            c3.metric("Open", analytics["open"])
            c4.metric("Overdue", analytics["overdue"])
            st.dataframe(analytics["module_summary"], use_container_width=True)
            if ppt_file and st.button("Generate editable PowerPoint", type="primary"):
                output = generate_report(ppt_file, analytics, week_end)
                st.download_button("Download generated PowerPoint", output,
                                   file_name=f"AMS_Weekly_Status_{week_end:%Y%m%d}.pptx",
                                   mime="application/vnd.openxmlformats-officedocument.presentationml.presentation")
    except Exception as exc:
        st.exception(exc)
else:
    st.markdown("### Start here")
    st.write("Upload the Excel workbook created for this project. The application validates the source data, calculates core KPIs and prepares an editable PowerPoint output.")
