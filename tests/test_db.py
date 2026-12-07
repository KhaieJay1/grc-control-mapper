import pytest
from src.db import (
    get_db,
    get_all_frameworks,
    get_controls_by_framework,
    get_control_by_id,
    get_mapping_stats
)

def test_database_frameworks_count(db_path):
    frameworks = get_all_frameworks(db_path)
    assert len(frameworks) == 13
    fw_ids = {f.framework_id for f in frameworks}
    assert {"ISO27001", "NIST_CSF_V2", "SOC2_TSC", "DORA", "EU_AI_ACT", "GDPR", "EU_NIS2", "HIPAA", "US_NIST_AI_RMF", "US_CCPA_CPRA", "PCI_DSS_V4", "CANADA_LAW25_AI", "CANADA_PIPEDA_OSFI"}.issubset(fw_ids)

def test_database_controls_count(db_path):
    stats = get_mapping_stats(db_path)
    assert stats["total_controls"] == 154
    assert stats["controls_per_framework"]["ISO27001"] == 24
    assert stats["controls_per_framework"]["NIST_CSF_V2"] == 18
    assert stats["controls_per_framework"]["SOC2_TSC"] == 17
    assert stats["controls_per_framework"]["DORA"] == 12
    assert stats["controls_per_framework"]["EU_AI_ACT"] == 12
    assert stats["controls_per_framework"]["GDPR"] == 12

def test_database_mappings_count(db_path):
    stats = get_mapping_stats(db_path)
    assert stats["total_mappings"] == 155
    assert stats["mappings_per_type"]["EXACT_EQUIVALENT"] >= 25

def test_control_lookup_valid(db_path):
    iso_ctrl = get_control_by_id("ISO-A.5.15", db_path)
    assert iso_ctrl is not None
    assert iso_ctrl.control_id == "ISO-A.5.15"
    assert iso_ctrl.framework_id == "ISO27001"
    assert "access control" in iso_ctrl.title.lower()

    dora_ctrl = get_control_by_id("DORA-Art.10", db_path)
    assert dora_ctrl is not None
    assert dora_ctrl.framework_id == "DORA"
    assert "anomalous" in dora_ctrl.title.lower()

def test_control_lookup_nonexistent(db_path):
    ctrl = get_control_by_id("NONEXISTENT-CONTROL-99", db_path)
    assert ctrl is None
