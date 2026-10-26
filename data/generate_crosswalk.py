import os
import json

data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(data_dir, exist_ok=True)

mappings = [
    # -------------------------------------------------------------
    # ACCESS CONTROL & IDENTITY MANAGEMENT
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.5.15",
        "target_control_id": "NIST-PR.AA-05",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both establish rules for logical access control adhering to least privilege and need-to-know principles.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.15",
        "target_control_id": "SOC2-CC6.1",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct alignment on restricting logical access to protected assets based on business need and role.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.15",
        "target_control_id": "DORA-Art.9",
        "mapping_type": "SUBSUMES",
        "rationale": "DORA Art. 9 mandates robust access control architectures as part of fundamental ICT protection measures.",
        "confidence_score": 0.92
    },
    {
        "source_control_id": "ISO-A.8.2",
        "target_control_id": "NIST-PR.AA-05",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "ISO A.8.2 specifically addresses privileged access rights management, which is a key element of NIST PR.AA-05 least privilege.",
        "confidence_score": 0.95
    },
    {
        "source_control_id": "ISO-A.8.2",
        "target_control_id": "SOC2-CC6.3",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Both mandate formal authorization, modification, and quarterly recertification of privileged system access rights.",
        "confidence_score": 0.95
    },
    {
        "source_control_id": "ISO-A.8.5",
        "target_control_id": "NIST-PR.AA-03",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern secure user authentication technologies including multi-factor authentication (MFA) enforcement.",
        "confidence_score": 0.99
    },
    {
        "source_control_id": "ISO-A.8.5",
        "target_control_id": "SOC2-CC6.1",
        "mapping_type": "SUBSUMES",
        "rationale": "SOC 2 CC6.1 logical access criteria explicitly requires multi-factor authentication and identity verification.",
        "confidence_score": 0.94
    },
    {
        "source_control_id": "SOC2-CC6.2",
        "target_control_id": "NIST-PR.AA-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern user registration, credential lifecycle, onboarding, and prompt deprovisioning upon termination.",
        "confidence_score": 0.97
    },

    # -------------------------------------------------------------
    # CRYPTOGRAPHY & DATA PROTECTION
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.8.24",
        "target_control_id": "NIST-PR.DS-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern the use of cryptographic controls and key management to protect data at rest.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.8.24",
        "target_control_id": "NIST-PR.DS-02",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern cryptographic protocols (e.g. TLS 1.3) to protect data in transit.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.8.24",
        "target_control_id": "SOC2-CC6.7",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct alignment on encryption mechanisms to protect data during transmission and movement.",
        "confidence_score": 0.95
    },
    {
        "source_control_id": "ISO-A.8.24",
        "target_control_id": "DORA-Art.9",
        "mapping_type": "SUBSUMES",
        "rationale": "DORA Art. 9 explicitly mandates strong encryption protocols for data both in transit and at rest.",
        "confidence_score": 0.94
    },
    {
        "source_control_id": "SOC2-C1.1",
        "target_control_id": "ISO-A.8.12",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Data classification and handling (SOC 2 C1.1) is enforced technically via Data Leakage Prevention (ISO A.8.12).",
        "confidence_score": 0.90
    },

    # -------------------------------------------------------------
    # INCIDENT MANAGEMENT & LOGGING
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.5.24",
        "target_control_id": "NIST-RS.MA-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both establish the requirement for formal information security incident management planning and response execution.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.24",
        "target_control_id": "SOC2-CC7.3",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both require documented procedures to detect, evaluate, contain, and remediate security events.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.5.24",
        "target_control_id": "DORA-Art.17",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "DORA Art. 17 defines the mandatory process to detect, manage, and notify ICT-related incidents.",
        "confidence_score": 0.96
    },
    {
        "source_control_id": "DORA-Art.19",
        "target_control_id": "NIST-RS.CO-02",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern the external reporting of major cybersecurity incidents to regulators and authorities within mandatory timelines.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.8.15",
        "target_control_id": "NIST-DE.CM-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Continuous logging and recording of system activities to enable threat detection and forensic investigation.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.8.16",
        "target_control_id": "NIST-DE.AE-02",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern the proactive monitoring of networks and systems for anomalous behavioral activity.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.8.16",
        "target_control_id": "SOC2-CC7.2",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct match on monitoring components for anomalies indicative of security incidents.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.8.16",
        "target_control_id": "DORA-Art.10",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "DORA Art. 10 mandates prompt automated detection of anomalous activities and single points of failure.",
        "confidence_score": 0.96
    },
    {
        "source_control_id": "ISO-A.5.28",
        "target_control_id": "SOC2-CC7.3",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Forensic evidence collection procedures in ISO A.5.28 support root-cause analysis in SOC 2 CC7.3.",
        "confidence_score": 0.92
    },

    # -------------------------------------------------------------
    # BUSINESS CONTINUITY & RESILIENCE
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.5.29",
        "target_control_id": "NIST-PR.IR-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern maintaining infrastructure resilience, redundancy, and operational continuity during disruption.",
        "confidence_score": 0.95
    },
    {
        "source_control_id": "ISO-A.5.30",
        "target_control_id": "DORA-Art.11",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both define ICT readiness, business continuity policies, and digital operational resilience requirements.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "ISO-A.5.30",
        "target_control_id": "SOC2-A1.2",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct alignment on business continuity and disaster recovery execution to meet availability objectives.",
        "confidence_score": 0.96
    },
    {
        "source_control_id": "DORA-Art.12",
        "target_control_id": "SOC2-A1.2",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern automated backup policies, recovery procedures, and restoration testing.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "DORA-Art.12",
        "target_control_id": "NIST-RC.RP-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Restoring systems and data from verified clean backups as part of incident recovery execution.",
        "confidence_score": 0.96
    },

    # -------------------------------------------------------------
    # THIRD-PARTY & SUPPLY CHAIN RISK
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.5.19",
        "target_control_id": "NIST-GV.SC-04",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern third-party supply chain risk management, vendor evaluation, and contractual requirements.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.19",
        "target_control_id": "SOC2-CC9.2",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct alignment on assessing and managing third-party vendor risks.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.19",
        "target_control_id": "DORA-Art.28",
        "mapping_type": "SUBSUMES",
        "rationale": "DORA Art. 28 sets explicit statutory requirements for financial entities managing ICT third-party risk.",
        "confidence_score": 0.95
    },
    {
        "source_control_id": "DORA-Art.30",
        "target_control_id": "SOC2-CC9.2",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "DORA Art. 30 mandates strict contractual clauses (audit rights, SLA guarantees) in vendor contracts.",
        "confidence_score": 0.93
    },

    # -------------------------------------------------------------
    # VULNERABILITY MANAGEMENT & TESTING
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.8.8",
        "target_control_id": "NIST-ID.RA-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern technical vulnerability identification, scanning, and risk assessment.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.8.8",
        "target_control_id": "SOC2-CC7.1",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern detection and management of vulnerabilities arising from system configurations and software.",
        "confidence_score": 0.97
    },
    {
        "source_control_id": "DORA-Art.24",
        "target_control_id": "ISO-A.8.8",
        "mapping_type": "SUBSUMES",
        "rationale": "DORA Art. 24 encompasses regular vulnerability assessments as part of digital operational resilience testing.",
        "confidence_score": 0.94
    },
    {
        "source_control_id": "DORA-Art.26",
        "target_control_id": "NIST-ID.RA-01",
        "mapping_type": "SUBSUMES",
        "rationale": "Advanced threat-led penetration testing (TLPT/TIBER-EU) represents specialized vulnerability discovery.",
        "confidence_score": 0.91
    },

    # -------------------------------------------------------------
    # CONFIGURATION & CHANGE MANAGEMENT
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.8.9",
        "target_control_id": "NIST-PR.PS-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern configuration baseline enforcement (e.g. CIS Benchmarks) and drift detection.",
        "confidence_score": 0.99
    },
    {
        "source_control_id": "ISO-A.8.32",
        "target_control_id": "SOC2-CC8.1",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both govern formal change authorization, peer review, automated testing, and release management.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.8.25",
        "target_control_id": "SOC2-CC8.1",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Secure development lifecycle (SDLC) controls integrate directly into software change management gates.",
        "confidence_score": 0.92
    },

    # -------------------------------------------------------------
    # ENDPOINT & MALWARE DEFENSE
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.8.7",
        "target_control_id": "SOC2-CC6.8",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Direct alignment on anti-malware protection and endpoint defense software.",
        "confidence_score": 0.99
    },
    {
        "source_control_id": "ISO-A.8.1",
        "target_control_id": "NIST-PR.DS-01",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Endpoint security requirements include full disk encryption to protect data at rest on user devices.",
        "confidence_score": 0.93
    },

    # -------------------------------------------------------------
    # GOVERNANCE & TRAINING
    # -------------------------------------------------------------
    {
        "source_control_id": "ISO-A.5.1",
        "target_control_id": "NIST-GV.OC-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both establish the mandate for comprehensive, approved information security and cybersecurity policies.",
        "confidence_score": 0.98
    },
    {
        "source_control_id": "ISO-A.5.1",
        "target_control_id": "DORA-Art.6",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both require a formal, documented risk management framework approved by executive leadership.",
        "confidence_score": 0.96
    },
    {
        "source_control_id": "ISO-A.6.3",
        "target_control_id": "NIST-PR.AT-01",
        "mapping_type": "EXACT_EQUIVALENT",
        "rationale": "Both require mandatory cybersecurity awareness and security education training for all personnel.",
        "confidence_score": 0.99
    },
    {
        "source_control_id": "SOC2-CC1.1",
        "target_control_id": "NIST-GV.OC-01",
        "mapping_type": "PARTIAL_OVERLAP",
        "rationale": "Both govern tone-at-the-top, compliance oversight, and ethical business conduct.",
        "confidence_score": 0.90
    }
]

with open(os.path.join(data_dir, "crosswalk_mappings.json"), "w", encoding="utf-8") as f:
    json.dump(mappings, f, indent=2)

print(f"Written {len(mappings)} authoritative crosswalk mappings.")
