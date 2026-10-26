import os
import json

data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(data_dir, exist_ok=True)

# 1. ISO/IEC 27001:2022 Annex A Controls
iso_controls = [
    {
        "control_id": "ISO-A.5.1",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Policies for information security",
        "description": "Information security policy and topic-specific policies shall be defined, approved by management, published, communicated to and acknowledged by relevant personnel and relevant interested parties, and reviewed at planned intervals and if significant changes occur.",
        "guidance": "Management review, distribution records, periodic review schedule, change-triggered reviews."
    },
    {
        "control_id": "ISO-A.5.7",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Threat intelligence",
        "description": "Information relating to information security threats shall be collected and analyzed to produce threat intelligence.",
        "guidance": "Tactical, operational, and strategic threat intelligence sources, feeds, and automated alerting."
    },
    {
        "control_id": "ISO-A.5.15",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Access control",
        "description": "Rules to control physical and logical access to information and other associated assets shall be established and implemented based on business and information security requirements.",
        "guidance": "Need-to-know, need-to-use, least privilege, segregation of duties, formal authorization process."
    },
    {
        "control_id": "ISO-A.5.19",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Information security in supplier relationships",
        "description": "Processes and procedures shall be defined and implemented to manage the information security risks associated with the use of supplier's products or services.",
        "guidance": "Supplier risk assessments, contractual security requirements, third-party due diligence."
    },
    {
        "control_id": "ISO-A.5.24",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Information security incident management planning and preparation",
        "description": "The organization shall plan and prepare for managing information security incidents by defining, establishing and communicating information security incident management processes, roles and responsibilities.",
        "guidance": "Incident response plan, escalation matrix, communication protocols, table-top exercises."
    },
    {
        "control_id": "ISO-A.5.25",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Assessment and decision on information security events",
        "description": "The organization shall assess information security events and decide if they are to be categorized as information security incidents.",
        "guidance": "Severity classification rubric, triage workflows, containment authorization."
    },
    {
        "control_id": "ISO-A.5.28",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Collection of evidence",
        "description": "The organization shall define and implement procedures for the identification, collection, acquisition and preservation of evidence related to information security events.",
        "guidance": "Chain of custody, forensic soundness, timestamp verification, cryptographic hashing."
    },
    {
        "control_id": "ISO-A.5.29",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "Information security during disruption",
        "description": "The organization shall plan how to maintain information security at an appropriate level during disruption.",
        "guidance": "Business continuity plans, disaster recovery protocols, failover security testing."
    },
    {
        "control_id": "ISO-A.5.30",
        "framework_id": "ISO27001",
        "category": "Organizational",
        "title": "ICT readiness for business continuity",
        "description": "ICT readiness shall be planned, implemented, maintained and tested based on business continuity objectives and ICT continuity requirements.",
        "guidance": "RTO, RPO, high availability architectures, backup testing, resilience validation."
    },
    {
        "control_id": "ISO-A.6.1",
        "framework_id": "ISO27001",
        "category": "People",
        "title": "Screening",
        "description": "Background verification checks on all candidates to become personnel shall be carried out proportional to the business classification of the information to be accessed and the perceived risks.",
        "guidance": "Pre-employment screening, criminal checks where lawful, identity verification, qualification checks."
    },
    {
        "control_id": "ISO-A.6.3",
        "framework_id": "ISO27001",
        "category": "People",
        "title": "Information security awareness, education and training",
        "description": "Personnel of the organization and relevant interested parties shall receive appropriate information security awareness, education and training and regular updates of the organization's information security policy.",
        "guidance": "Annual training, phishing simulations, role-based security training for developers and admins."
    },
    {
        "control_id": "ISO-A.8.1",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "User endpoint devices",
        "description": "Information stored on, processed by or accessible via user endpoint devices shall be protected.",
        "guidance": "Full disk encryption (BitLocker/FileVault), EDR, auto-lock, remote wipe, patch enforcement."
    },
    {
        "control_id": "ISO-A.8.2",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Privileged access rights",
        "description": "The allocation and use of privileged access rights shall be restricted and managed.",
        "guidance": "PAM, MFA for all admin logins, just-in-time access, regular privilege recertification."
    },
    {
        "control_id": "ISO-A.8.5",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Secure authentication",
        "description": "Secure authentication technologies and procedures shall be implemented based on information access restrictions and the topic-specific policy on access control.",
        "guidance": "Multi-factor authentication (MFA), password complexity, certificate-based authentication."
    },
    {
        "control_id": "ISO-A.8.7",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Protection against malware",
        "description": "Protection against malware shall be implemented and supported by appropriate user awareness.",
        "guidance": "Real-time anti-malware, automated signature updates, heuristic scanning, endpoint isolation."
    },
    {
        "control_id": "ISO-A.8.8",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Management of technical vulnerabilities",
        "description": "Information about technical vulnerabilities of information systems in use shall be obtained, the organization's exposure to such vulnerabilities evaluated and appropriate measures taken.",
        "guidance": "Vulnerability scanning, patch management SLAs, CVSS severity scoring, zero-day mitigation."
    },
    {
        "control_id": "ISO-A.8.9",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Configuration management",
        "description": "Configurations, including security configurations, of hardware, software, services and networks shall be established, documented, implemented, monitored and reviewed.",
        "guidance": "CIS Benchmarks, golden images, Infrastructure-as-Code drift detection, baseline lockdowns."
    },
    {
        "control_id": "ISO-A.8.12",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Data leakage prevention",
        "description": "Data leakage prevention measures shall be applied to systems, networks and any other devices that process, store or transmit sensitive information.",
        "guidance": "DLP agents, cloud egress inspection, USB port restrictions, sensitive data tagging."
    },
    {
        "control_id": "ISO-A.8.15",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Logging",
        "description": "Logs that record activities, exceptions, faults and other relevant events shall be produced, stored, protected and analyzed.",
        "guidance": "Audit trails, centralized SIEM ingestion, log tamper-proofing, log retention minimum 1 year."
    },
    {
        "control_id": "ISO-A.8.16",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Monitoring activities",
        "description": "Networks, systems and applications shall be monitored for anomalous behavior and appropriate actions taken to evaluate potential information security incidents.",
        "guidance": "SOC operations, UEBA, automated anomaly alerting, baseline threshold detection."
    },
    {
        "control_id": "ISO-A.8.20",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Network security",
        "description": "Networks and network devices shall be secured, managed and controlled to protect information in systems and applications.",
        "guidance": "Network segmentation, firewall rules, zero trust network architecture, IDS/IPS."
    },
    {
        "control_id": "ISO-A.8.24",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Use of cryptography",
        "description": "Rules for the effective use of cryptography, including cryptographic key management, shall be defined and implemented.",
        "guidance": "TLS 1.3, AES-256 for data at rest, KMS/HSM key rotation, deprecation of weak ciphers."
    },
    {
        "control_id": "ISO-A.8.25",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Secure development lifecycle",
        "description": "Rules for the secure development of software and systems shall be established and applied.",
        "guidance": "SAST, DAST, dependency scanning, code reviews, secure architecture review."
    },
    {
        "control_id": "ISO-A.8.32",
        "framework_id": "ISO27001",
        "category": "Technological",
        "title": "Change management",
        "description": "Changes to information processing facilities and information systems shall be subject to change management procedures.",
        "guidance": "Change Advisory Board (CAB), peer reviews, automated regression testing, rollback plans."
    }
]

with open(os.path.join(data_dir, "iso27001_2022.json"), "w", encoding="utf-8") as f:
    json.dump(iso_controls, f, indent=2)

print(f"Written {len(iso_controls)} ISO 27001 controls.")
