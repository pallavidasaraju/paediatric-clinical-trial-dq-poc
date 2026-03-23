"""Tests for the Paediatric Clinical Trial Data Quality Dashboard sample data generators."""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import pandas as pd
from sample_data import (
    generate_ecrf_entries,
    generate_query_log,
    generate_audit_trail,
    generate_data_quality_summary,
)


class TestEcrfEntries:
    def test_shape(self):
        df = generate_ecrf_entries(100)
        assert len(df) == 100

    def test_required_columns(self):
        df = generate_ecrf_entries()
        for col in ["entry_id", "study", "patient_id", "form_name", "entry_date", "complete", "has_query"]:
            assert col in df.columns

    def test_unique_entry_ids(self):
        df = generate_ecrf_entries(200)
        assert df["entry_id"].nunique() == 200

    def test_complete_is_boolean(self):
        df = generate_ecrf_entries(50)
        assert df["complete"].dtype == bool

    def test_valid_form_names(self):
        df = generate_ecrf_entries()
        from sample_data import CRF_FORMS
        assert set(df["form_name"].unique()).issubset(set(CRF_FORMS))

    def test_positive_days_to_complete(self):
        df = generate_ecrf_entries()
        assert (df["days_to_complete"] >= 0).all()


class TestQueryLog:
    def test_shape(self):
        df = generate_query_log(60)
        assert len(df) == 60

    def test_required_columns(self):
        df = generate_query_log()
        for col in ["query_id", "study", "patient_id", "query_type", "raised_date", "status", "priority"]:
            assert col in df.columns

    def test_unique_query_ids(self):
        df = generate_query_log(120)
        assert df["query_id"].nunique() == 120

    def test_valid_priorities(self):
        df = generate_query_log()
        assert set(df["priority"].unique()).issubset({"Critical", "Major", "Minor"})

    def test_valid_statuses(self):
        df = generate_query_log()
        assert set(df["status"].unique()).issubset({"Open", "Answered", "Closed", "Pending Site Response"})

    def test_resolved_date_after_raised(self):
        df = generate_query_log(100)
        resolved = df.dropna(subset=["resolved_date"])
        resolved = resolved.copy()
        resolved["raised_date"] = pd.to_datetime(resolved["raised_date"])
        resolved["resolved_date"] = pd.to_datetime(resolved["resolved_date"])
        assert (resolved["resolved_date"] >= resolved["raised_date"]).all()

    def test_non_negative_days_open(self):
        df = generate_query_log()
        assert (df["days_open"] >= 0).all()


class TestAuditTrail:
    def test_shape(self):
        df = generate_audit_trail(150)
        assert len(df) == 150

    def test_required_columns(self):
        df = generate_audit_trail()
        for col in ["event_id", "study", "event_datetime", "action_type", "user_id", "patient_id", "form_name"]:
            assert col in df.columns

    def test_unique_event_ids(self):
        df = generate_audit_trail(300)
        assert df["event_id"].nunique() == 300

    def test_valid_action_types(self):
        df = generate_audit_trail()
        valid = {"Entry Created", "Field Modified", "Query Raised", "Query Answered",
                 "Form Locked", "Form Unlocked", "Record Deleted", "User Access"}
        assert set(df["action_type"].unique()).issubset(valid)


class TestDataQualitySummary:
    def test_unique_months(self):
        df = generate_data_quality_summary(9)
        assert df["reporting_month"].nunique() == 9

    def test_required_columns(self):
        df = generate_data_quality_summary()
        for col in ["reporting_month", "study", "total_forms", "forms_complete", "completeness_pct", "outstanding_queries"]:
            assert col in df.columns

    def test_completeness_pct_range(self):
        df = generate_data_quality_summary()
        assert (df["completeness_pct"] >= 0).all()
        assert (df["completeness_pct"] <= 100).all()

    def test_forms_complete_not_exceed_total(self):
        df = generate_data_quality_summary()
        assert (df["forms_complete"] <= df["total_forms"]).all()

    def test_outstanding_queries_non_negative(self):
        df = generate_data_quality_summary()
        assert (df["outstanding_queries"] >= 0).all()

    def test_positive_form_counts(self):
        df = generate_data_quality_summary()
        assert (df["total_forms"] > 0).all()
