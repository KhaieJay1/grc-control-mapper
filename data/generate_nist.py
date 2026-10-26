import os
import json

data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(data_dir, exist_ok=True)

# 2. NIST CSF 2.0 Controls
nist_controls = [
    {
        "control_id": "NIST-GV.OC-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Govern (GV)",
        "title": "Organizational Context Policy & Mandates",
        "description": "The organizational mission, objectives, stakeholders, and legal, regulatory, and contractual requirements regarding cybersecurity risk management are understood and integrated into policy.",
        "guidance": "Executive cybersecurity charter, alignment with regulatory mandates (DORA, GDPR, SEC), annual policy review."
    },
    {
        "control_id": "NIST-GV.RM-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Govern (GV)",
        "title": "Risk Management Strategy",
        "description": "Risk management objectives are established and agreed to by organizational stakeholders.",
        "guidance": "Risk appetite statements, tolerance thresholds, quantitative and qualitative risk criteria."
    },
    {
        "control_id": "NIST-GV.SC-04",
        "framework_id": "NIST_CSF_V2",
        "category": "Govern (GV)",
        "title": "Supply Chain Risk Management",
        "description": "Suppliers are known and prioritized by criticality, with requirements to identify, assess, and monitor supply chain risk.",
        "guidance": "Third-party vendor risk management, SOC 2 report evaluations, continuous vendor monitoring."
    },
    {
        "control_id": "NIST-ID.AM-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Identify (ID)",
        "title": "Asset Inventory & Tracking",
        "description": "Inventories of hardware, software, services, and external information systems managed by the organization are maintained.",
        "guidance": "CMDB, automated discovery agents, cloud asset tagging, deprecation tracking."
    },
    {
        "control_id": "NIST-ID.RA-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Identify (ID)",
        "title": "Vulnerability Identification & Assessment",
        "description": "Vulnerabilities in assets are identified, validated, and recorded.",
        "guidance": "Automated network/infrastructure scanning, SAST/DAST, bug bounty programs, CVSS risk prioritization."
    },
    {
        "control_id": "NIST-PR.AA-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Identity & Credential Management",
        "description": "Identities and credentials for authorized users, services, and hardware are managed by the organization.",
        "guidance": "SSO integration, centralized IAM, identity lifecycle management, service account rotation."
    },
    {
        "control_id": "NIST-PR.AA-03",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Access Authentication & MFA",
        "description": "Users, services, and hardware are authenticated.",
        "guidance": "FIDO2/WebAuthn, MFA enforcement, certificate-based mutual TLS, passwordless authentication."
    },
    {
        "control_id": "NIST-PR.AA-05",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Least Privilege & Access Control",
        "description": "Access permissions, entitlements, and authorizations are defined, granted, and reviewed, adhering to the principles of least privilege and separation of duties.",
        "guidance": "Role-Based Access Control (RBAC), quarterly access recertifications, privileged access management."
    },
    {
        "control_id": "NIST-PR.AT-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Cybersecurity Awareness Training",
        "description": "Personnel are provided with cybersecurity awareness and training so that they possess the knowledge to perform information security-related duties.",
        "guidance": "Mandatory annual training, simulated phishing, new-hire security onboarding."
    },
    {
        "control_id": "NIST-PR.DS-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Data-at-Rest Protection & Cryptography",
        "description": "The confidentiality, integrity, and availability of data-at-rest are protected.",
        "guidance": "AES-256 disk encryption, database field-level encryption, customer-managed keys (CMK)."
    },
    {
        "control_id": "NIST-PR.DS-02",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Data-in-Transit Protection",
        "description": "The confidentiality, integrity, and availability of data-in-transit are protected.",
        "guidance": "Enforced TLS 1.3, internal mTLS service mesh, disabling legacy SSL/TLS protocols."
    },
    {
        "control_id": "NIST-PR.PS-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Configuration Baselines & Maintenance",
        "description": "Configuration baselines are maintained, and changes to hardware, software, firmware, and networks are controlled.",
        "guidance": "CIS Benchmarks, golden master images, change authorization gates, automated drift detection."
    },
    {
        "control_id": "NIST-PR.IR-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Protect (PR)",
        "title": "Resilience & Continuity Architecture",
        "description": "Networks and environments are protected from adverse events through resilience architectures and redundancy.",
        "guidance": "Multi-region redundancy, automated failover, load balancing, air-gapped immutable backups."
    },
    {
        "control_id": "NIST-DE.CM-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Detect (DE)",
        "title": "Continuous Network & Host Monitoring",
        "description": "Networks and physical assets are monitored to identify potential cybersecurity events.",
        "guidance": "EDR agents, network flow logging, centralized SIEM correlation rules."
    },
    {
        "control_id": "NIST-DE.AE-02",
        "framework_id": "NIST_CSF_V2",
        "category": "Detect (DE)",
        "title": "Anomalous Activity Detection",
        "description": "Potentially adverse events are analyzed to understand activity, magnitude, and scope.",
        "guidance": "Automated security analytics, UEBA, threshold triggers, suspicious login detection."
    },
    {
        "control_id": "NIST-RS.MA-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Respond (RS)",
        "title": "Incident Management Execution",
        "description": "The incident response plan is executed once an incident is declared.",
        "guidance": "CSIRT activation, containment procedures, evidence acquisition protocols."
    },
    {
        "control_id": "NIST-RS.CO-02",
        "framework_id": "NIST_CSF_V2",
        "category": "Respond (RS)",
        "title": "Incident Reporting & Communication",
        "description": "Stakeholders are informed of cybersecurity events according to policy and regulatory reporting obligations.",
        "guidance": "Regulatory reporting timelines (DORA 4-hour initial notice, GDPR 72-hour notice, SEC 4-day disclosure)."
    },
    {
        "control_id": "NIST-RC.RP-01",
        "framework_id": "NIST_CSF_V2",
        "category": "Recover (RC)",
        "title": "Recovery Plan Execution",
        "description": "The recovery portion of the incident response plan is executed to restore affected systems and assets.",
        "guidance": "Restoration from clean backups, integrity verification, phased service resumption."
    }
]

with open(os.path.join(data_dir, "nist_csf_v2.json"), "w", encoding="utf-8") as f:
    json.dump(nist_controls, f, indent=2)

print(f"Written {len(nist_controls)} NIST CSF 2.0 controls.")
