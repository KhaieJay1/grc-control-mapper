# GRC Control Cross-Mapper & Local RAG Gap Assessor

[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![Tests](https://img.shields.io/badge/pytest-22%20passed%20(100%25)-brightgreen.svg)]()
[![Privacy](https://img.shields.io/badge/privacy-100%25%20local%20%2F%20air--gapped-success.svg)]()
[![Frameworks](https://img.shields.io/badge/frameworks-13%20EU%20%7C%20US%20%7C%20Canada%20%7C%20Global-orange.svg)]()

An enterprise-grade Governance, Risk, and Compliance (GRC) intelligence engine that automates cross-framework control harmonization, lexical search, and local RAG-powered policy gap assessments. 

Designed for GRC Engineers, Lead Auditors, and Information Security teams who manage compliance across 13 overlapping regulatory standards (**ISO/IEC 27001:2022**, **NIST CSF 2.0**, **SOC 2 Type II**, **EU DORA**, **EU AI Act**, **GDPR**, **EU NIS 2**, **HIPAA**, **PCI DSS v4.0.1**, **US CCPA/CPRA**, **NIST AI RMF**, **Canada PIPEDA / OSFI B-13**, and **Quebec Law 25 / OSFI E-23**) without leaking proprietary policies to third-party cloud LLMs.

---

## 📌 Executive Problem Statement

Enterprise compliance teams waste hundreds of hours manually cross-referencing controls across spreadsheets:
1. **Redundant Control Auditing:** Organizations implementing ISO 27001 and SOC 2 frequently test identical access control or cryptographic safeguards multiple times due to lack of normalized crosswalk mappings.
2. **Regulatory Fragmentation:** The introduction of new frameworks like **EU DORA (Regulation 2022/2554)** and **NIST CSF 2.0** (with its new *Govern* function) creates compliance blind spots in existing security policies.
3. **Data Privacy & AI Risk:** Uploading draft corporate policies or internal security controls to external commercial LLMs violates strict confidentiality and data protection mandates.

**Solution:** This workstation runs **100% locally and air-gapped**. It stores authoritative mappings in a relational SQLite knowledge base, indexes controls via a fast relevance search engine, and evaluates internal policy text against regulatory mandates using either a local Ollama LLM (`llama3.2`) or a sub-second deterministic rule-based engine.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Ingestion ["Authoritative Standards (13 Raw JSON Files)"]
        F1["Core Security (ISO 27001, NIST CSF 2.0, SOC 2, PCI DSS)<br/>(67 Controls)"]
        F2["EU Regulations (DORA, EU AI Act, GDPR, NIS 2)<br/>(44 Controls)"]
        F3["US Standards (HIPAA, CCPA/CPRA, NIST AI RMF)<br/>(29 Controls)"]
        F4["Canada Standards (PIPEDA/OSFI B-13, Law 25/OSFI E-23)<br/>(14 Controls)"]
        CW["155 Bidirectional Crosswalks<br/>(Confidence & Rationales)"]
    end

    subgraph Core ["Local GRC Knowledge Engine"]
        DB[("SQLite Knowledge Base<br/>grc_knowledge_base.db")]
        SE["Weighted Search Engine<br/>(Tokenized BM25-style)"]
        MX["Crosswalk Mapper &<br/>Control Harmonizer"]
    end

    subgraph Assessor ["Dual-Mode Gap Evaluator"]
        LLM["Local Ollama LLM<br/>(llama3.2 air-gapped)"]
        DET["Deterministic Rule Engine<br/>(Sub-second Fallback)"]
    end

    subgraph Output ["Executive Reporting Layer"]
        CLI["Interactive CLI Engine"]
        MD["Executive Markdown Report"]
        JSON["Machine-Readable JSON Schema"]
    end

    F1 --> DB
    F2 --> DB
    F3 --> DB
    F4 --> DB
    CW --> DB

    DB --> SE
    DB --> MX

    SE --> Assessor
    MX --> Assessor

    Assessor --> LLM
    Assessor --> DET

    Assessor --> Output
    Output --> CLI
    Output --> MD
    Output --> JSON
```

---

## 📊 Database & Mapping Metrics

The relational database (`grc_knowledge_base.db`) is pre-seeded with authoritative standards and verified cross-framework relationships:

| Metric | Count | Details |
|---|---|---|
| **Supported Frameworks** | **13** | ISO 27001:2022, NIST CSF 2.0, SOC 2 TSC, HIPAA, EU DORA, EU AI Act, GDPR, Quebec Law 25 / OSFI E-23, EU NIS 2, PCI DSS v4.0.1, US CCPA/CPRA, NIST AI RMF, Canada PIPEDA / OSFI B-13 |
| **Total Curated Controls** | **154** | High-impact controls spanning Governance, Access, Crypto, AI Oversight, Privacy, Incident Response, & Resilience |
| **Cross-Framework Mappings** | **155** | Bidirectional relationships with confidence scores and audit rationales |
| **Exact Equivalents** | **109** | 1:1 control parity across frameworks |
| **Strong Overlaps** | **32** | High-alignment controls sharing core technical or governance requirements |
| **Partial Overlaps** | **8** | Complementary controls with overlapping domain scopes |
| **Subsumptive Relationships** | **6** | Broad controls covering specific mandates |

### Controls per Framework
- **ISO/IEC 27001:2022 (`ISO27001`):** 24 controls
- **NIST CSF 2.0 (`NIST_CSF_V2`):** 18 controls
- **SOC 2 Type II (`SOC2_TSC`):** 17 controls
- **HIPAA Security Rule (`HIPAA`):** 13 controls
- **EU DORA (`DORA`):** 12 controls
- **EU AI Act (`EU_AI_ACT`):** 12 controls
- **EU GDPR (`GDPR`):** 12 controls
- **Quebec Law 25 / OSFI E-23 (`CANADA_LAW25_AI`):** 8 controls
- **EU NIS 2 (`EU_NIS2`):** 8 controls
- **PCI DSS v4.0.1 (`PCI_DSS_V4`):** 8 controls
- **US CCPA / CPRA (`US_CCPA_CPRA`):** 8 controls
- **NIST AI RMF (`US_NIST_AI_RMF`):** 8 controls
- **Canada PIPEDA / OSFI B-13 (`CANADA_PIPEDA_OSFI`):** 6 controls

---

## ⚡ Key Capabilities

### 1. Bidirectional Crosswalk Mapping
Query any control from any framework to immediately discover its equivalents, subsuming mandates, and partial overlaps across all other standards:
- Maps `ISO-A.5.15` (Access Control) $\rightarrow$ `NIST-PR.AA-05`, `SOC2-CC6.1`, `DORA-Art.9`.
- Maps `DORA-Art.19` (Major Incident Reporting) $\rightarrow$ `ISO-A.5.24`, `NIST-RS.MA-01`, `SOC2-CC7.3`.
- Provides explicit **confidence ratings** and **auditor rationale** for each relationship.

### 2. Multi-Framework Control Harmonizer
Given a primary control requirement, the harmonizer retrieves all associated cross-framework obligations into a consolidated compliance package, eliminating duplicative audit inquiries.

### 3. Relevance Search Engine
Instant search across all 154 controls using tokenized, weighted search against control IDs, titles, categories, descriptions, and implementation guidance. Supports scoping by individual framework.

### 4. Dual-Mode Local Policy Gap Assessor
Feed raw policy markdown or text into the assessor to evaluate whether internal governance satisfies regulatory controls:
- **Local Ollama Mode:** Connects to local `http://localhost:11434` running `llama3.2`. Analyzes policy semantics, identifies specific omissions, cites clauses, and provides actionable remediation steps formatted in strict JSON.
- **Deterministic Rule Mode (`--offline`):** Fast, air-gapped heuristic evaluation comparing regulatory requirement tokens with policy declarations in under 50ms (ideal for CI/CD pipelines and unit testing).

---

## 🚀 Quickstart & Usage

### Prerequisites
- Python 3.10+ (tested on Python 3.13)
- Optional: [Ollama](https://ollama.ai/) with `llama3.2` installed (`ollama pull llama3.2`) for local LLM gap assessment.

### Installation
```bash
git clone https://github.com/KhaieJay1/grc-control-mapper.git
cd grc-control-mapper
pip install -r requirements.txt

# Seed the SQLite database
python data/seed_db.py
```

### CLI Command Reference

#### 1. Inspect Database Statistics
```bash
python -m src.cli stats
```
```text
=== GRC CONTROL CROSS-MAPPER DATABASE METRICS ===
Total Frameworks: 13
Total Controls:   154
Total Cross-Walk Mappings: 155

Controls per Framework:
  - ISO27001: 24 controls
  - NIST_CSF_V2: 18 controls
  - SOC2_TSC: 17 controls
  - HIPAA: 13 controls
  - DORA: 12 controls
  - EU_AI_ACT: 12 controls
  - GDPR: 12 controls
  - CANADA_LAW25_AI: 8 controls
  - EU_NIS2: 8 controls
  - PCI_DSS_V4: 8 controls
  - US_CCPA_CPRA: 8 controls
  - US_NIST_AI_RMF: 8 controls
  - CANADA_PIPEDA_OSFI: 6 controls
```

#### 2. Cross-Framework Mapping Lookup
Find all mapped controls for ISO 27001:2022 Annex A.5.15 (Access Control):
```bash
python -m src.cli map ISO-A.5.15
```
```text
================================================================================
PRIMARY CONTROL: ISO-A.5.15 (ISO27001)
Title:    Access control
Category: Organizational
Desc:     Rules to control physical and logical access to information and other associated assets shall be established and implemented.
================================================================================

CROSS-FRAMEWORK MAPPED CONTROLS (3 found):
--------------------------------------------------------------------------------
1. NIST-PR.AA-05 (NIST_CSF_V2)
   Title:        Least Privilege & Access Control
   Relationship: EXACT_EQUIVALENT (Confidence: 95.0%)
   Rationale:    Direct 1:1 mapping on identity, credentialing, and access authorization architectures.

2. SOC2-CC6.1 (SOC2_TSC)
   Title:        Logical Access Architecture & RBAC
   Relationship: EXACT_EQUIVALENT (Confidence: 95.0%)
   Rationale:    Direct equivalence in establishing baseline logical access controls and role-based segregation.

3. DORA-Art.9 (DORA)
   Title:        Protection and Prevention Controls
   Relationship: SUBSUMES (Confidence: 85.0%)
   Rationale:    DORA Article 9 mandates logical access architecture within broader ICT protection controls.
```

#### 3. Search Regulatory Controls
Search for cryptographic and key management controls:
```bash
python -m src.cli search "encryption"
```
```text
Found 6 controls matching 'encryption':

+--------------+-------------+-----------------------+------------------------------------------+-------------+
| Control ID   | Framework   | Category              | Title                                    |   Relevance |
+==============+=============+=======================+==========================================+=============+
| ISO-A.8.24   | ISO27001    | Technological         | Use of cryptography                      |        12.0 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
| NIST-PR.DS-01| NIST_CSF_V2 | Protect (PR)          | Data Protection at Rest                  |        11.5 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
| NIST-PR.DS-02| NIST_CSF_V2 | Protect (PR)          | Data Protection in Transit               |        11.5 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
| SOC2-CC6.7   | SOC2_TSC    | Logical & Physical    | Data Transmission Encryption             |        11.0 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
| SOC2-CC6.6   | SOC2_TSC    | Logical & Physical    | Boundary Protection & Logical Isolation  |         8.0 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
| DORA-Art.9   | DORA        | ICT Risk Management   | Protection and Prevention Controls       |         7.5 |
+--------------+-------------+-----------------------+------------------------------------------+-------------+
```

#### 4. Audit a Policy Against Framework Mandates
Run an automated audit on an internal Access Control policy:
```bash
# Full local LLM audit (requires Ollama)
python -m src.cli assess --policy sample_policies/access_control_policy.md --name "Access Control Policy" --output markdown --save sample_reports/audit_result.md

# Fast deterministic audit (instant sub-second evaluation)
python -m src.cli assess --policy sample_policies/access_control_policy.md --name "Access Control Policy" --output markdown --offline
```

---

## 📋 Sample Audit Report Output

```markdown
# GRC Policy Compliance & Gap Assessment Report
**Policy Evaluated:** `Access Control & Identity Management Policy`  
**Evaluation Engine:** Local Ollama (llama3.2)  
**Overall Compliance Score:** **80.0%**

## Executive Summary
| Metric                   | Result                 |
|--------------------------|------------------------|
| Total Controls Evaluated | 5                      |
| Fully Compliant          | 3 (Pass)               |
| Partially Compliant      | 2 (Remediation Needed) |
| Non-Compliant            | 0 (Deficiency)         |

### Control Assessment Highlights:
- **`SOC2-CC6.1` (Logical Access Architecture & RBAC):** `[PASS] COMPLIANT` (Confidence: 95%)  
  *Finding:* Policy explicitly defines RBAC, separation of duties, and quarterly access reviews.
- **`ISO-A.8.2` (Privileged Access Rights):** `[WARN] PARTIALLY COMPLIANT` (Confidence: 85%)  
  *Finding:* Privileged access controls are defined, but lacks explicit PAM break-glass emergency procedures and audit logging of session recordings.  
  *Remediation:* Incorporate Privileged Access Management (PAM) vaulting and break-glass approval workflow into Section 4.
```

---

## 🧪 Testing & Verification

The suite includes **22 comprehensive unit and integration tests** verifying database relational integrity, bidirectional crosswalk queries, search relevance scoring, deterministic audit heuristics, and CLI execution.

To run the complete test suite:
```bash
# Fast offline execution (sub-second)
GRC_OFFLINE_MODE=1 pytest tests -v
```
```text
============================= test session starts =============================
platform win32 -- Python 3.13.3, pytest-9.1.1, pluggy-1.7.0
rootdir: ./grc-control-mapper
collected 22 items

tests/test_cli.py::test_cli_stats PASSED                                 [  4%]
tests/test_cli.py::test_cli_frameworks PASSED                            [  9%]
tests/test_cli.py::test_cli_map PASSED                                   [ 13%]
tests/test_cli.py::test_cli_search PASSED                                [ 18%]
tests/test_cli.py::test_cli_assess_markdown PASSED                       [ 22%]
tests/test_db.py::test_database_frameworks_count PASSED                  [ 27%]
tests/test_db.py::test_database_controls_count PASSED                    [ 31%]
tests/test_db.py::test_database_mappings_count PASSED                    [ 36%]
tests/test_db.py::test_control_lookup_valid PASSED                       [ 40%]
tests/test_db.py::test_control_lookup_nonexistent PASSED                 [ 45%]
tests/test_evaluator.py::test_evaluator_deterministic_compliant PASSED   [ 50%]
tests/test_evaluator.py::test_evaluator_deterministic_non_compliant PASSED [ 54%]
tests/test_evaluator.py::test_assess_policy_end_to_end PASSED            [ 59%]
tests/test_mappings.py::test_crosswalk_bidirectional_iso_to_soc2 PASSED  [ 63%]
tests/test_mappings.py::test_crosswalk_confidence_scores PASSED          [ 68%]
tests/test_mappings.py::test_crosswalk_dora_incident_reporting PASSED    [ 72%]
tests/test_mappings.py::test_harmonize_controls PASSED                   [ 77%]
tests/test_search.py::test_search_exact_id PASSED                        [ 81%]
tests/test_search.py::test_search_by_keyword_access PASSED               [ 86%]
tests/test_search.py::test_search_by_keyword_cryptography PASSED         [ 90%]
tests/test_search.py::test_search_framework_filter PASSED                [ 95%]
tests/test_search.py::test_search_empty_or_short_query PASSED            [100%]

============================= 22 passed in 1.65s ==============================
```

---

## ⚖️ Scope, Analyst-Curated Subset & Limitations

- **Analyst-Curated Control Subset:** The SQLite database (`grc_knowledge_base.db`) contains a focused, high-impact baseline of **154 curated controls** across **13 EU, US, Canadian, and global frameworks**, along with **155 analyst-curated crosswalk mappings** (`EXACT_EQUIVALENT`, `STRONG_OVERLAP`, `PARTIAL_OVERLAP`, `SUBSUMES`). Running `python data/seed_db.py` reproduces the full 13-framework / 154-control / 155-mapping database from `data/raw/`.
- **Lexical Retrieval + Prompt Injection vs. Vector RAG:** The policy evaluator retrieves candidate controls from SQLite using weighted token + domain-synonym scoring (`src/search.py`) and injects them into a structured local Ollama (`llama3.2`) prompt (`src/evaluator.py`), rather than computing dense vector embeddings (`chromadb` / `FAISS`).
- **Offline Heuristic Mode (`--offline`):** The deterministic offline evaluator uses filtered domain keyword coverage for sub-second CI/CD execution and air-gapped environments where Ollama is unavailable; for semantic policy interpretation, run with a local Ollama model enabled.

---

## 📁 Repository Structure

```text
grc-control-mapper/
├── README.md                      # Executive documentation & architecture
├── requirements.txt               # Dependencies (pytest, tabulate, requests, pydantic)
├── grc_knowledge_base.db          # Pre-seeded SQLite database (13 frameworks, 154 controls, 155 mappings)
├── data/
│   ├── raw/
│   │   ├── frameworks.json        # Authoritative manifest of all 13 frameworks
│   │   ├── iso27001_2022.json     # ISO 27001 Annex A controls (+ 12 additional framework JSONs)
│   │   └── crosswalk_mappings.json# Authoritative 155 cross-framework mappings
│   └── seed_db.py                 # Reproducible SQLite seeding script (rebuilds all 13/154/155)
├── src/
│   ├── models.py                  # Pydantic data schemas & enums
│   ├── db.py                      # SQLite database access layer & queries
│   ├── search.py                  # Tokenized BM25-style search engine
│   ├── mapper.py                  # Crosswalk resolver & multi-framework harmonizer
│   ├── evaluator.py               # Local RAG gap assessor (Ollama + offline fallback)
│   ├── reporter.py                # Markdown, JSON, and terminal tabular formatters
│   └── cli.py                     # CLI entrypoint (map, search, assess, stats)
├── sample_policies/               # Real-world corporate policy templates
│   ├── access_control_policy.md
│   ├── encryption_key_management.md
│   └── incident_response_plan.md
├── sample_reports/                # Generated audit reports
│   └── sample_access_control_audit.md
└── tests/                         # Pytest test suite (22 unit & integration tests)
    ├── conftest.py
    ├── test_cli.py
    ├── test_db.py
    ├── test_evaluator.py
    ├── test_mappings.py
    └── test_search.py
```

---

## 🔒 Security & Data Confidentiality

- **Zero Third-Party Data Transmission:** Internal policies and audit logs remain strictly on the host. No external API keys or cloud credentials required.
- **Air-Gapped Operation:** Full offline evaluation mode (`--offline`) operates without any active network connection.
- **Sanitized Repository:** No real proprietary enterprise data, API credentials, or internal banking procedures are included.

---

## 👤 Author

**Kayode J. Afuvape, CCIBS**  
*Chartered Banker (Chartered Banker Institute) | Governance, Risk & Compliance (GRC) | Financial Crime & Analytics*  
- **GitHub:** [KhaieJay1](https://github.com/KhaieJay1)  
- **Research Hub:** [phrend-ai.github.io](https://phrend-ai.github.io/)  
- **Specializations:** ISO 27001, NIST CSF, DORA, EU AI Act, GDPR, SOC 2, AML/CTF Compliance, Regulatory Policy Automation.
