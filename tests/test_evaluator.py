import pytest
from src.evaluator import LocalRAGGapAssessor
from src.models import ComplianceStatus, Control

def test_evaluator_deterministic_compliant(db_path):
    assessor = LocalRAGGapAssessor(db_path)
    # Direct matching text for cryptography
    policy = """
    Rules for the effective use of cryptography, including cryptographic key management,
    shall be defined and implemented. TLS 1.3, AES-256 for data at rest, KMS/HSM key rotation,
    and deprecation of weak ciphers are strictly enforced.
    """
    ctrl = Control(
        control_id="ISO-A.8.24",
        framework_id="ISO27001",
        category="Technological",
        title="Use of cryptography",
        description="Rules for the effective use of cryptography, including cryptographic key management, shall be defined and implemented.",
        guidance="TLS 1.3, AES-256 for data at rest, KMS/HSM key rotation, deprecation of weak ciphers."
    )
    result = assessor._evaluate_deterministically(policy, ctrl)
    assert result.status == ComplianceStatus.COMPLIANT
    assert result.confidence >= 0.80
    assert "ISO-A.8.24" in result.relevant_clauses_cited

def test_evaluator_deterministic_non_compliant(db_path):
    assessor = LocalRAGGapAssessor(db_path)
    unrelated_policy = "We provide coffee and fruit snacks in the office kitchen every Tuesday morning."
    ctrl = Control(
        control_id="DORA-Art.19",
        framework_id="DORA",
        category="Incident Reporting",
        title="Reporting of Major ICT Incidents",
        description="Financial entities shall report major ICT-related incidents to the relevant competent authority within strict regulatory timelines.",
        guidance="Initial notification within 4 hours, intermediate report within 72 hours."
    )
    result = assessor._evaluate_deterministically(unrelated_policy, ctrl)
    assert result.status == ComplianceStatus.NON_COMPLIANT
    assert len(result.gaps) > 0
    assert len(result.remediation_steps) > 0

def test_assess_policy_end_to_end(db_path, sample_access_policy):
    assessor = LocalRAGGapAssessor(db_path, force_offline=True)
    report = assessor.assess_policy(
        policy_text=sample_access_policy,
        policy_name="Test Access Policy",
        max_controls_to_evaluate=4
    )
    assert report.total_controls_evaluated == 4
    assert report.policy_name == "Test Access Policy"
    assert 0.0 <= report.overall_compliance_percentage <= 100.0
    assert len(report.assessments) == 4
    for a in report.assessments:
        assert a.status in [ComplianceStatus.COMPLIANT, ComplianceStatus.PARTIALLY_COMPLIANT, ComplianceStatus.NON_COMPLIANT]
