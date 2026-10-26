import pytest
from src.search import ControlSearchEngine

def test_search_exact_id(db_path):
    engine = ControlSearchEngine(db_path)
    results = engine.search("ISO-A.5.15")
    assert len(results) > 0
    top_ctrl, score = results[0]
    assert top_ctrl.control_id == "ISO-A.5.15"
    assert score >= 10.0

def test_search_by_keyword_access(db_path):
    engine = ControlSearchEngine(db_path)
    results = engine.search("access control")
    assert len(results) > 0
    ctrl_ids = [c.control_id for c, _ in results]
    assert "ISO-A.5.15" in ctrl_ids or "NIST-PR.AA-05" in ctrl_ids

def test_search_by_keyword_cryptography(db_path):
    engine = ControlSearchEngine(db_path)
    results = engine.search("cryptography encryption")
    assert len(results) > 0
    ctrl_ids = [c.control_id for c, _ in results]
    assert "ISO-A.8.24" in ctrl_ids or "SOC2-CC6.7" in ctrl_ids

def test_search_framework_filter(db_path):
    engine = ControlSearchEngine(db_path)
    results = engine.search("incident", framework_id="DORA")
    assert len(results) > 0
    for ctrl, _ in results:
        assert ctrl.framework_id == "DORA"

def test_search_empty_or_short_query(db_path):
    engine = ControlSearchEngine(db_path)
    assert engine.search("") == []
    assert engine.search("a") == []
    assert engine.search("   ") == []
