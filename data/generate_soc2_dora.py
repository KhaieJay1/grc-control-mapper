import os
import json

data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")
os.makedirs(data_dir, exist_ok=True)

# 3. SOC 2 Type II Trust Services Criteria (2022)
soc2_controls = [
    {
        "control_id": "SOC2-CC1.1",
        "framework_id": "SOC2_TSC",
        "category": "Control Environment",
        "title": "Integrity and Ethical Values",
        "description": "The entity demonstrates a commitment to integrity and ethical values through defined codes of conduct, compliance oversight, and executive governance.",
        "guidance": "Code of conduct acknowledgement, whistleblower hotline, executive compliance oversight."
    },
    {
        "control_id": "SOC2-CC2.1",
        "framework_id": "SOC2_TSC",
        "category": "Communication and Information",
        "title": "Internal Security Communication",
        "description": "The entity obtains or generates and uses relevant, quality information to support the functioning of internal control, communicating responsibilities to personnel.",
        "guidance": "Security policy dissemination, operational procedures, security briefings."
    },
    {
        "control_id": "SOC2-CC3.2",
        "framework_id": "SOC2_TSC",
        "category": "Risk Assessment",
        "title": "Cybersecurity Risk Identification",
        "description": "The entity identifies risks to the achievement of its objectives across the entity and analyzes risks as a basis for determining how the risks should be managed.",
        "guidance": "Annual risk assessment, asset risk profiling, threat modeling for new services."
    },
    {
        "control_id": "SOC2-CC4.1",
        "framework_id": "SOC2_TSC",
        "category": "Monitoring Activities",
        "title": "Ongoing Security Evaluations",
        "description": "The entity selects, develops, and performs ongoing and/or separate evaluations to ascertain whether the components of internal control are present and functioning.",
        "guidance": "Internal audit cadence, automated continuous compliance scanning, vulnerability assessments."
    },
    {
        "control_id": "SOC2-CC6.1",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "Logical Access Architecture & RBAC",
        "description": "The entity implements logical access security software, infrastructure, and architectures over protected information assets to protect them from security events by establishing access based on business need.",
        "guidance": "Role-Based Access Control (RBAC), least privilege enforcement, network access segregation."
    },
    {
        "control_id": "SOC2-CC6.2",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "User Registration & Deprovisioning",
        "description": "Prior to issuing system credentials and granting system access, the entity registers and authorizes new internal and external users whose access is administered by the entity, and revokes credentials promptly upon termination.",
        "guidance": "HR-integrated automated offboarding, manager approval workflows, immediate credential revocation."
    },
    {
        "control_id": "SOC2-CC6.3",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "Role-Based Access Review & Recertification",
        "description": "The entity authorizes, modifies, or removes access to data, software, functions, and other protected information assets based on changes to business needs.",
        "guidance": "Quarterly user access reviews, privileged account recertification, segregation of duties enforcement."
    },
    {
        "control_id": "SOC2-CC6.6",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "Boundary Protection & Network Security",
        "description": "The entity implements logical boundaries and network protections to restrict unauthorized access to systems and sensitive data.",
        "guidance": "Firewall inspection, VPC network segmentation, intrusion prevention systems, zero trust ingress filters."
    },
    {
        "control_id": "SOC2-CC6.7",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "Data Transmission Protection & Encryption",
        "description": "The entity restricts the transmission, movement, and removal of information to authorized internal and external users and processes, protecting it during transmission.",
        "guidance": "Enforced TLS 1.3/HTTPS, SSH key management, VPNs for remote management."
    },
    {
        "control_id": "SOC2-CC6.8",
        "framework_id": "SOC2_TSC",
        "category": "Logical Access",
        "title": "Malware Protection & Endpoint Defense",
        "description": "The entity implements controls to prevent or detect and act upon the introduction of unauthorized or malicious software to meet the entity's objectives.",
        "guidance": "EDR agents, real-time file scanning, signature and behavioral heuristic monitoring."
    },
    {
        "control_id": "SOC2-CC7.1",
        "framework_id": "SOC2_TSC",
        "category": "System Operations",
        "title": "Vulnerability Management & Detection",
        "description": "To meet its objectives, the entity uses detection and monitoring procedures to identify changes to configurations that result in the introduction of new vulnerabilities.",
        "guidance": "Automated infrastructure vulnerability scanning, dynamic application security testing, dependency checking."
    },
    {
        "control_id": "SOC2-CC7.2",
        "framework_id": "SOC2_TSC",
        "category": "System Operations",
        "title": "Security Anomaly Monitoring & Alerting",
        "description": "The entity monitors system components and the operation of those components for anomalies that are indicative of malicious acts, natural disasters, and technical issues.",
        "guidance": "Centralized SIEM, real-time alert triage, 24/7 on-call incident response escalation."
    },
    {
        "control_id": "SOC2-CC7.3",
        "framework_id": "SOC2_TSC",
        "category": "System Operations",
        "title": "Security Incident Evaluation & Response",
        "description": "The entity evaluates security events to determine whether they could or have resulted in a failure of the entity to meet its objectives and takes containment action.",
        "guidance": "Formal incident response plan, incident classification matrix, post-mortem retrospectives."
    },
    {
        "control_id": "SOC2-CC8.1",
        "framework_id": "SOC2_TSC",
        "category": "Change Management",
        "title": "Software Change Authorization & Testing",
        "description": "The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements changes to infrastructure, data, software, and procedures.",
        "guidance": "Pull request peer reviews, automated CI/CD test gates, separation of dev/staging/prod environments."
    },
    {
        "control_id": "SOC2-CC9.2",
        "framework_id": "SOC2_TSC",
        "category": "Vendor Risk",
        "title": "Vendor & Third-Party Risk Oversight",
        "description": "The entity assesses and manages risks associated with vendors and business partners who provide products or services used in systems.",
        "guidance": "Annual vendor SOC 2 review, vendor security questionnaire triage, contractual security clauses."
    },
    {
        "control_id": "SOC2-A1.2",
        "framework_id": "SOC2_TSC",
        "category": "Availability",
        "title": "Disaster Recovery & Data Backup",
        "description": "The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements recovery policies, procedures, and backup mechanisms to meet availability objectives.",
        "guidance": "Automated encrypted backups, annual disaster recovery tabletop/failover test, documented RTO/RPO."
    },
    {
        "control_id": "SOC2-C1.1",
        "framework_id": "SOC2_TSC",
        "category": "Confidentiality",
        "title": "Confidential Data Classification & Handling",
        "description": "The entity identifies and maintains confidential information to meet the entity's objectives related to confidentiality.",
        "guidance": "Data classification policy, sensitive data tagging, cryptographic encryption at rest."
    }
]

# 4. EU DORA (Regulation EU 2022/2554)
dora_controls = [
    {
        "control_id": "DORA-Art.6",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "ICT Risk Management Framework",
        "description": "Financial entities shall have a sound, comprehensive and well-documented ICT risk management framework as part of their overall risk management system.",
        "guidance": "Documented digital resilience strategy, executive management accountability, annual framework review."
    },
    {
        "control_id": "DORA-Art.8",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "Identification of ICT Assets & Critical Functions",
        "description": "Financial entities shall identify, classify and adequately document all ICT supported business functions, the information assets and the ICT assets supporting those functions.",
        "guidance": "Criticality mapping, dependency maps between ICT assets and critical financial services."
    },
    {
        "control_id": "DORA-Art.9",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "Protection and Prevention Measures",
        "description": "Financial entities shall continuously monitor and control the security and functioning of ICT systems and tools and shall deploy ICT security policies, mechanisms, and protocols to protect data in transit and at rest.",
        "guidance": "Strong cryptographic mechanisms, network segmentation, robust access controls and identity management."
    },
    {
        "control_id": "DORA-Art.10",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "Detection of Anomalous Activities",
        "description": "Financial entities shall have in place mechanisms to promptly detect anomalous activities, including ICT network performance issues and ICT-related incidents, and to identify potential material single points of failure.",
        "guidance": "Continuous automated monitoring, alert thresholds, SOC capabilities, anomaly detection."
    },
    {
        "control_id": "DORA-Art.11",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "ICT Business Continuity Policy",
        "description": "Financial entities shall put in place a sound and comprehensive ICT business continuity policy as an integral part of their operational business continuity management.",
        "guidance": "ICT business impact analysis, defined RTO/RPO for critical services, redundancy architectures."
    },
    {
        "control_id": "DORA-Art.12",
        "framework_id": "DORA",
        "category": "ICT Risk Management",
        "title": "Backup Policies and Recovery Procedures",
        "description": "For the purpose of ensuring the restoration of ICT systems and data with minimum downtime and limited disruption, financial entities shall design and maintain backup policies and procedures.",
        "guidance": "Immutable backup copies, segregated storage, regular restoration testing."
    },
    {
        "control_id": "DORA-Art.17",
        "framework_id": "DORA",
        "category": "Incident Reporting",
        "title": "ICT-Related Incident Management Process",
        "description": "Financial entities shall define, establish and implement an ICT-related incident management process to detect, manage and notify ICT-related incidents.",
        "guidance": "Early warning indicators, severity assessment criteria, formal escalation procedures."
    },
    {
        "control_id": "DORA-Art.19",
        "framework_id": "DORA",
        "category": "Incident Reporting",
        "title": "Reporting of Major ICT Incidents",
        "description": "Financial entities shall report major ICT-related incidents to the relevant competent authority within strict regulatory timelines.",
        "guidance": "Initial notification within 4 hours of classification, intermediate report within 72 hours, final root-cause report within 1 month."
    },
    {
        "control_id": "DORA-Art.24",
        "framework_id": "DORA",
        "category": "Resilience Testing",
        "title": "General Requirements for Digital Operational Resilience Testing",
        "description": "Financial entities shall establish, maintain and review a sound and comprehensive digital operational resilience testing programme as an integral part of the ICT risk-management framework.",
        "guidance": "Vulnerability assessments, software scanning, network security assessments, scenario-based testing."
    },
    {
        "control_id": "DORA-Art.26",
        "framework_id": "DORA",
        "category": "Resilience Testing",
        "title": "Threat-Led Penetration Testing (TLPT)",
        "description": "Financial entities identified as significant or critical shall carry out advanced threat-led penetration testing at least every 3 years based on TIBER-EU methodologies.",
        "guidance": "Red-teaming, live production environment simulation, third-party provider inclusion."
    },
    {
        "control_id": "DORA-Art.28",
        "framework_id": "DORA",
        "category": "Third-Party Risk",
        "title": "ICT Third-Party Risk Principles",
        "description": "Financial entities shall manage ICT third-party risk as an integral component of ICT risk within their ICT risk management framework.",
        "guidance": "Register of information on all third-party arrangements, concentration risk assessment, exit strategies."
    },
    {
        "control_id": "DORA-Art.30",
        "framework_id": "DORA",
        "category": "Third-Party Risk",
        "title": "Key Contractual Provisions for ICT Services",
        "description": "Contracts for ICT services supporting critical or important functions shall include mandatory provisions on security standards, audit rights, and termination assistance.",
        "guidance": "Unrestricted inspection and audit rights, guaranteed recovery time objectives, mandatory incident cooperation."
    }
]

with open(os.path.join(data_dir, "soc2_tsc_2022.json"), "w", encoding="utf-8") as f:
    json.dump(soc2_controls, f, indent=2)

with open(os.path.join(data_dir, "dora_eu_2022_2554.json"), "w", encoding="utf-8") as f:
    json.dump(dora_controls, f, indent=2)

print(f"Written {len(soc2_controls)} SOC 2 controls.")
print(f"Written {len(dora_controls)} DORA controls.")
