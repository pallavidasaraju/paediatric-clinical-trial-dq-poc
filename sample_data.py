"""
sample_data.py — Synthetic paediatric clinical trial data for Sheffield Children's NHS POC.
Generates realistic eCRF entry tracking, GCP query management, audit trails, and data quality reporting.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

STUDIES = [
    "BEACON-Paeds-001", "HAEMO-KIDS-002", "ONCO-SOLID-003",
    "NEURO-TRIAL-004", "CARDIAC-PAEDS-005"
]
STUDY_PHASES = {"BEACON-Paeds-001": "Phase II", "HAEMO-KIDS-002": "Phase III",
                "ONCO-SOLID-003": "Phase II", "NEURO-TRIAL-004": "Phase I",
                "CARDIAC-PAEDS-005": "Phase III"}
THERAPEUTIC_AREAS = {
    "BEACON-Paeds-001": "Oncology", "HAEMO-KIDS-002": "Haematology",
    "ONCO-SOLID-003": "Oncology", "NEURO-TRIAL-004": "Neurology",
    "CARDIAC-PAEDS-005": "Cardiology"
}
CRF_FORMS = [
    "Inclusion/Exclusion Criteria", "Demography", "Medical History",
    "Concomitant Medications", "Adverse Event", "Efficacy Assessment",
    "Laboratory Results", "Study Drug Administration", "End of Study"
]
QUERY_TYPES = [
    "Missing data field", "Out-of-range value", "Date inconsistency",
    "Missing signature", "Concomitant medication not recorded",
    "Adverse event not graded", "Lab value requires clarification",
    "Protocol deviation - undocumented"
]
QUERY_STATUS = ["Open", "Answered", "Closed", "Pending Site Response"]
SITES = ["Sheffield Children's Hospital", "Great Ormond Street Hospital",
         "Alder Hey Children's NHS FT", "Birmingham Children's Hospital"]


def generate_ecrf_entries(n_entries: int = 200) -> pd.DataFrame:
    """
    eCRF data entry log — tracks form completion and data entry quality across trial studies.
    Mirrors clinical trial database management responsibilities.
    """
    records = []
    base = datetime(2024, 6, 1)
    for i in range(n_entries):
        study = random.choice(STUDIES)
        entry_date = base + timedelta(days=random.randint(0, 270))
        records.append({
            "entry_id": f"eCRF-{10000 + i}",
            "study": study,
            "therapeutic_area": THERAPEUTIC_AREAS[study],
            "site": random.choice(SITES),
            "patient_id": f"PAT-{random.randint(1001, 1200):04d}",
            "form_name": random.choice(CRF_FORMS),
            "entry_date": entry_date.strftime("%Y-%m-%d"),
            "entered_by": f"DC{random.randint(1, 5):02d}",
            "complete": random.random() > 0.12,
            "has_query": random.random() > 0.75,
            "days_to_complete": random.randint(0, 21)
        })
    return pd.DataFrame(records)


def generate_query_log(n_queries: int = 120) -> pd.DataFrame:
    """
    GCP data query management log — tracks discrepancies and resolutions.
    Supports data integrity monitoring and audit trail for clinical trials.
    """
    records = []
    base = datetime(2024, 6, 1)
    for i in range(n_queries):
        study = random.choice(STUDIES)
        raised = base + timedelta(days=random.randint(0, 270))
        resolved = raised + timedelta(days=random.randint(1, 45)) if random.random() > 0.30 else None
        status = "Closed" if resolved else random.choice(QUERY_STATUS[:3])
        records.append({
            "query_id": f"QRY-{2024 + i // 100}-{i + 1:04d}",
            "study": study,
            "therapeutic_area": THERAPEUTIC_AREAS[study],
            "site": random.choice(SITES),
            "patient_id": f"PAT-{random.randint(1001, 1200):04d}",
            "form_name": random.choice(CRF_FORMS),
            "query_type": random.choice(QUERY_TYPES),
            "raised_date": raised.strftime("%Y-%m-%d"),
            "resolved_date": resolved.strftime("%Y-%m-%d") if resolved else None,
            "days_open": (resolved - raised).days if resolved else (datetime.now() - raised).days,
            "status": status,
            "priority": random.choices(["Critical", "Major", "Minor"], weights=[0.15, 0.45, 0.40])[0]
        })
    return pd.DataFrame(records)


def generate_audit_trail(n_events: int = 300) -> pd.DataFrame:
    """
    Data audit trail — tracks all data entry, modification, and access events.
    Supports GCP compliance and data traceability requirements.
    """
    action_types = ["Entry Created", "Field Modified", "Query Raised", "Query Answered",
                    "Form Locked", "Form Unlocked", "Record Deleted", "User Access"]
    records = []
    base = datetime(2024, 6, 1)
    for i in range(n_events):
        event_dt = base + timedelta(days=random.randint(0, 270), hours=random.randint(8, 17))
        study = random.choice(STUDIES)
        records.append({
            "event_id": f"AUD-{i + 1:06d}",
            "study": study,
            "event_datetime": event_dt.strftime("%Y-%m-%d %H:%M"),
            "action_type": random.choice(action_types),
            "user_id": f"DC{random.randint(1, 5):02d}",
            "patient_id": f"PAT-{random.randint(1001, 1200):04d}",
            "form_name": random.choice(CRF_FORMS),
            "field_name": random.choice(["dob", "weight_kg", "dose_mg", "adverse_event_grade", "lab_value", "visit_date"]),
            "reason_for_change": random.choices(["Data correction", "Site clarification", "Protocol amendment", None], weights=[0.4, 0.3, 0.2, 0.1])[0]
        })
    return pd.DataFrame(records)


def generate_data_quality_summary(n_months: int = 9) -> pd.DataFrame:
    """
    Monthly data quality summary by study — tracks completeness, query rates, and resolution times.
    Mirrors clinical trial data manager reporting requirements.
    """
    records = []
    base = datetime(2024, 6, 1)
    for m in range(n_months):
        month = (base + pd.DateOffset(months=m)).strftime("%Y-%m")
        for study in STUDIES:
            total_forms = random.randint(40, 120)
            complete = int(total_forms * random.uniform(0.82, 0.98))
            queries_raised = random.randint(3, 25)
            queries_resolved = int(queries_raised * random.uniform(0.60, 0.95))
            records.append({
                "reporting_month": month,
                "study": study,
                "therapeutic_area": THERAPEUTIC_AREAS[study],
                "phase": STUDY_PHASES[study],
                "total_forms": total_forms,
                "forms_complete": complete,
                "completeness_pct": round(complete / total_forms * 100, 1),
                "queries_raised": queries_raised,
                "queries_resolved": queries_resolved,
                "outstanding_queries": queries_raised - queries_resolved,
                "avg_query_resolution_days": round(random.uniform(3.0, 18.0), 1)
            })
    return pd.DataFrame(records)


if __name__ == "__main__":
    print("eCRF entries shape:", generate_ecrf_entries().shape)
    print("Query log shape:", generate_query_log().shape)
    print("Audit trail shape:", generate_audit_trail().shape)
    print("DQ summary shape:", generate_data_quality_summary().shape)
    print("All datasets generated successfully.")
