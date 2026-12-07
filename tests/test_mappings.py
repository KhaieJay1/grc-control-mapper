import pytest
from src.mapper import CrossFrameworkMapper
from src.models import MappingType

def test_crosswalk_bidirectional_iso_to_soc2(db_path):
    mapper = CrossFrameworkMapper(db_path)
    
    # Query ISO-A.5.15 -> should find SOC2-CC6.1 and NIST-PR.AA-05 and DORA-Art.9
    cw_iso = mapper.get_crosswalk("ISO-A.5.15")
    assert cw_iso is not None
    assert cw_iso.primary_control.control_id == "ISO-A.5.15"
    
    target_ids = {mc.control.control_id for mc in cw_iso.mapped_controls}
    assert "SOC2-CC6.1" in target_ids
    assert "NIST-PR.AA-05" in target_ids
    assert "DORA-Art.9" in target_ids

    # Query SOC2-CC6.1 -> should bidirectionally resolve ISO-A.5.15
    cw_soc2 = mapper.get_crosswalk("SOC2-CC6.1")
    assert cw_soc2 is not None
    target_soc2_ids = {mc.control.control_id for mc in cw_soc2.mapped_controls}
    assert "ISO-A.5.15" in target_soc2_ids

def test_crosswalk_confidence_scores(db_path):
    mapper = CrossFrameworkMapper(db_path)
    cw = mapper.get_crosswalk("ISO-A.8.24") # Cryptography
    assert cw is not None
    assert len(cw.mapped_controls) >= 3

    for mc in cw.mapped_controls:
        assert 0.0 <= mc.confidence_score <= 1.0
        assert mc.rationale != ""
        assert mc.mapping_type in [MappingType.EXACT_EQUIVALENT, MappingType.STRONG_OVERLAP, MappingType.SUBSUMES, MappingType.PARTIAL_OVERLAP]

def test_crosswalk_dora_incident_reporting(db_path):
    mapper = CrossFrameworkMapper(db_path)
    cw = mapper.get_crosswalk("DORA-Art.19")
    assert cw is not None
    mapped_fws = {mc.control.framework_id for mc in cw.mapped_controls}
    assert "NIST_CSF_V2" in mapped_fws

def test_harmonize_controls(db_path):
    mapper = CrossFrameworkMapper(db_path)
    # Harmonizing a core set of ISO controls
    harmonized = mapper.harmonize_controls(["ISO-A.5.15", "ISO-A.8.24", "ISO-A.5.24"])
    
    assert "ISO27001" in harmonized
    assert "NIST_CSF_V2" in harmonized
    assert "SOC2_TSC" in harmonized
    assert "DORA" in harmonized

    # Each target framework should have controls covered
    assert len(harmonized["NIST_CSF_V2"]) >= 3
    assert len(harmonized["SOC2_TSC"]) >= 3
    assert len(harmonized["DORA"]) >= 2
