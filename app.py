"""
Paediatric Clinical Trial Data Quality Dashboard
=================================================
Proof-of-concept clinical research data management dashboard demonstrating:
- eCRF data entry tracking and completeness monitoring
- GCP query management and resolution tracking
- Data audit trail with traceability and change management
- Monthly data quality reporting by study

Built to demonstrate core skills for Clinical Research Data Manager roles.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sample_data import (
    generate_ecrf_entries,
    generate_query_log,
    generate_audit_trail,
    generate_data_quality_summary,
)

st.set_page_config(
    page_title="Paediatric Clinical Trial Data Quality Dashboard",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Sidebar ────────────────────────────────────────────────────────────────────
st.sidebar.title("🔬 Paediatric Clinical\nTrial Data Manager")
st.sidebar.markdown("**Research Data Manager POC**")
module = st.sidebar.radio(
    "Select Module",
    ["📋 eCRF Entry Tracker", "🔍 Query Management", "📜 Audit Trail", "📊 Data Quality Summary"],
)
st.sidebar.markdown("---")
st.sidebar.caption("Demonstrates: eCRF data management, GCP query handling, audit trail, and clinical trial data quality reporting.")


# ── Data loading ────────────────────────────────────────────────────────────────
@st.cache_data
def load_all():
    return {
        "ecrf": generate_ecrf_entries(200),
        "queries": generate_query_log(120),
        "audit": generate_audit_trail(300),
        "dq_summary": generate_data_quality_summary(9),
    }

data = load_all()


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 1 — eCRF Entry Tracker
# ══════════════════════════════════════════════════════════════════════════════
if module == "📋 eCRF Entry Tracker":
    st.title("eCRF Data Entry Tracker")
    st.markdown("Monitors eCRF form completion and data entry quality across paediatric clinical trial studies.")

    ecrf = data["ecrf"]
    study_filter = st.selectbox("Filter by Study", ["All"] + sorted(ecrf["study"].unique()))
    if study_filter != "All":
        ecrf = ecrf[ecrf["study"] == study_filter]

    col1, col2, col3, col4 = st.columns(4)
    complete = ecrf[ecrf["complete"]]
    incomplete = ecrf[~ecrf["complete"]]
    with_query = ecrf[ecrf["has_query"]]

    col1.metric("Total Forms", len(ecrf))
    col2.metric("Complete", len(complete))
    col3.metric("Incomplete", len(incomplete), delta=f"-{len(incomplete)}", delta_color="inverse")
    col4.metric("With Queries", len(with_query), delta=f"-{len(with_query)}", delta_color="inverse")

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        by_form = ecrf.groupby("form_name")["complete"].agg(["sum", "count"]).reset_index()
        by_form.columns = ["Form", "Complete", "Total"]
        by_form["Completeness %"] = (by_form["Complete"] / by_form["Total"] * 100).round(1)
        fig_form = px.bar(by_form.sort_values("Completeness %"),
                          x="Completeness %", y="Form", orientation="h",
                          title="Completeness by CRF Form",
                          color="Completeness %", color_continuous_scale="RdYlGn")
        fig_form.add_vline(x=90, line_dash="dash", line_color="red", annotation_text="90% target")
        st.plotly_chart(fig_form, use_container_width=True)

    with col_b:
        by_site = ecrf.groupby("site")["complete"].agg(["sum", "count"]).reset_index()
        by_site.columns = ["Site", "Complete", "Total"]
        by_site["Completeness %"] = (by_site["Complete"] / by_site["Total"] * 100).round(1)
        fig_site = px.bar(by_site, x="Site", y="Completeness %",
                          title="Completeness by Site",
                          color="Completeness %", color_continuous_scale="Blues")
        st.plotly_chart(fig_site, use_container_width=True)

    st.subheader("Incomplete Forms Requiring Action")
    st.dataframe(incomplete[["entry_id", "study", "site", "patient_id", "form_name", "entry_date", "days_to_complete"]].sort_values("days_to_complete", ascending=False).head(30), use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 2 — Query Management
# ══════════════════════════════════════════════════════════════════════════════
elif module == "🔍 Query Management":
    st.title("GCP Data Query Management")
    st.markdown("Tracks data discrepancies and resolutions — supports GCP compliance and data integrity monitoring.")

    qry = data["queries"]
    col1, col2, col3, col4 = st.columns(4)
    open_q = qry[qry["status"] == "Open"]
    closed_q = qry[qry["status"] == "Closed"]
    critical = qry[qry["priority"] == "Critical"]
    avg_days = round(qry[qry["status"] == "Closed"]["days_open"].mean(), 1)

    col1.metric("Total Queries", len(qry))
    col2.metric("Open", len(open_q), delta=f"-{len(open_q)}", delta_color="inverse")
    col3.metric("Critical", len(critical), delta=f"-{len(critical)}", delta_color="inverse")
    col4.metric("Avg Resolution (days)", avg_days)

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        by_type = qry.groupby("query_type").size().reset_index(name="count").sort_values("count", ascending=False)
        fig_type = px.bar(by_type, x="count", y="query_type", orientation="h",
                          title="Queries by Type",
                          color="count", color_continuous_scale="Reds",
                          labels={"count": "Queries", "query_type": "Query Type"})
        st.plotly_chart(fig_type, use_container_width=True)

    with col_b:
        status_counts = qry["status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Count"]
        fig_status = px.pie(status_counts, names="Status", values="Count",
                            title="Query Status Distribution",
                            color_discrete_map={
                                "Closed": "#00A651",
                                "Open": "#D0021B",
                                "Answered": "#F5A623",
                                "Pending Site Response": "#005EB8"
                            })
        st.plotly_chart(fig_status, use_container_width=True)

    st.subheader("Open & Critical Queries")
    urgent = qry[qry["status"].isin(["Open", "Pending Site Response"])].sort_values("days_open", ascending=False)
    st.dataframe(urgent[["query_id", "study", "site", "patient_id", "form_name", "query_type", "raised_date", "days_open", "priority"]], use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 3 — Audit Trail
# ══════════════════════════════════════════════════════════════════════════════
elif module == "📜 Audit Trail":
    st.title("Data Audit Trail")
    st.markdown("Complete audit trail of all data entry, modification, and access events — GCP traceability requirement.")

    audit = data["audit"]
    col1, col2, col3 = st.columns(3)
    modifications = audit[audit["action_type"] == "Field Modified"]
    deletions = audit[audit["action_type"] == "Record Deleted"]

    col1.metric("Total Events", len(audit))
    col2.metric("Modifications", len(modifications))
    col3.metric("Deletions", len(deletions), delta=f"-{len(deletions)}", delta_color="inverse")

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        by_action = audit["action_type"].value_counts().reset_index()
        by_action.columns = ["Action", "Count"]
        fig_action = px.bar(by_action, x="Count", y="Action", orientation="h",
                            title="Events by Action Type",
                            color="Count", color_continuous_scale="Purples")
        st.plotly_chart(fig_action, use_container_width=True)

    with col_b:
        by_user = audit.groupby("user_id").size().reset_index(name="count")
        fig_user = px.pie(by_user, names="user_id", values="count",
                          title="Activity by Data Coordinator")
        st.plotly_chart(fig_user, use_container_width=True)

    st.subheader("Recent Audit Events")
    st.dataframe(audit.sort_values("event_datetime", ascending=False).head(50)[["event_id", "event_datetime", "action_type", "user_id", "study", "patient_id", "form_name", "reason_for_change"]], use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# MODULE 4 — Data Quality Summary
# ══════════════════════════════════════════════════════════════════════════════
elif module == "📊 Data Quality Summary":
    st.title("Monthly Data Quality Summary")
    st.markdown("Study-level data quality reporting — completeness rates, query volumes, and resolution performance.")

    dq = data["dq_summary"]
    month_sel = st.selectbox("Select Reporting Month", sorted(dq["reporting_month"].unique(), reverse=True))
    dq_m = dq[dq["reporting_month"] == month_sel]

    col1, col2, col3, col4 = st.columns(4)
    avg_completeness = round(dq_m["completeness_pct"].mean(), 1)
    total_outstanding = dq_m["outstanding_queries"].sum()
    avg_resolution = round(dq_m["avg_query_resolution_days"].mean(), 1)

    col1.metric("Avg Completeness", f"{avg_completeness}%")
    col2.metric("Outstanding Queries", int(total_outstanding), delta=f"-{int(total_outstanding)}", delta_color="inverse")
    col3.metric("Avg Resolution (days)", avg_resolution)
    col4.metric("Studies Reporting", len(dq_m))

    st.markdown("---")
    fig_comp = px.bar(dq_m.sort_values("completeness_pct"),
                      x="study", y="completeness_pct",
                      title=f"Data Completeness by Study — {month_sel}",
                      color="completeness_pct", color_continuous_scale="RdYlGn",
                      labels={"completeness_pct": "Completeness (%)", "study": "Study"})
    fig_comp.add_hline(y=90, line_dash="dash", line_color="red", annotation_text="90% target")
    st.plotly_chart(fig_comp, use_container_width=True)

    st.subheader("Study Quality Report")
    st.dataframe(dq_m[["study", "therapeutic_area", "phase", "total_forms", "forms_complete", "completeness_pct", "queries_raised", "outstanding_queries", "avg_query_resolution_days"]], use_container_width=True)
