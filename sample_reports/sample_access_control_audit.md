# GRC Policy Compliance & Gap Assessment Report
**Policy Evaluated:** `Access Control & Identity Management Policy`  
**Audit Timestamp:** 2026-10-26 11:30:19  
**Evaluation Engine:** Deterministic Rule-Based Audit Engine (Offline)  
**Overall Compliance Score:** **80.0%**

## Executive Summary
| Metric                   | Result                 |
|--------------------------|------------------------|
| Total Controls Evaluated | 5                      |
| Fully Compliant          | 3 (Pass)               |
| Partially Compliant      | 2 (Remediation Needed) |
| Non-Compliant            | 0 (Deficiency)         |

---

## Control-by-Control Gap Assessment
### 1. `NIST-PR.AA-05`: Least Privilege & Access Control (NIST_CSF_V2)
- **Status:** `[PASS] COMPLIANT` (Confidence: 91%)
- **Auditor Finding:** Policy explicitly satisfies core requirements for NIST-PR.AA-05 (Least Privilege & Access Control).
- **Clauses Cited:** NIST-PR.AA-05

### 2. `SOC2-CC6.1`: Logical Access Architecture & RBAC (SOC2_TSC)
- **Status:** `[WARN] PARTIALLY COMPLIANT` (Confidence: 77%)
- **Auditor Finding:** Policy addresses aspects of Logical Access Architecture & RBAC but lacks formal specifications for architecture, architectures, events.
- **Clauses Cited:** SOC2-CC6.1
- **Identified Deficiencies / Gaps:**
  - Missing explicit governance language for: architecture, architectures, events
- **Recommended Remediation Actions:**
  - Incorporate specific provisions addressing Logical Access Architecture & RBAC per SOC2_TSC standards.

### 3. `ISO-A.8.2`: Privileged access rights (ISO27001)
- **Status:** `[PASS] COMPLIANT` (Confidence: 87%)
- **Auditor Finding:** Policy explicitly satisfies core requirements for ISO-A.8.2 (Privileged access rights).
- **Clauses Cited:** ISO-A.8.2

### 4. `SOC2-CC6.3`: Role-Based Access Review & Recertification (SOC2_TSC)
- **Status:** `[WARN] PARTIALLY COMPLIANT` (Confidence: 81%)
- **Auditor Finding:** Policy addresses aspects of Role-Based Access Review & Recertification but lacks formal specifications for authorizes, functions, protected.
- **Clauses Cited:** SOC2-CC6.3
- **Identified Deficiencies / Gaps:**
  - Missing explicit governance language for: authorizes, functions, protected
- **Recommended Remediation Actions:**
  - Incorporate specific provisions addressing Role-Based Access Review & Recertification per SOC2_TSC standards.

### 5. `ISO-A.5.15`: Access control (ISO27001)
- **Status:** `[PASS] COMPLIANT` (Confidence: 87%)
- **Auditor Finding:** Policy explicitly satisfies core requirements for ISO-A.5.15 (Access control).
- **Clauses Cited:** ISO-A.5.15

---
*Report generated deterministically by GRC Control Cross-Mapper & Local RAG Assessor.*