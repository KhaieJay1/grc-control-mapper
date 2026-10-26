import json
from typing import List
from tabulate import tabulate
from .models import PolicyAuditReport, ControlWithCrosswalk, ComplianceStatus

class AuditReporter:
    @staticmethod
    def to_markdown(report: PolicyAuditReport) -> str:
        md = []
        md.append(f"# GRC Policy Compliance & Gap Assessment Report")
        md.append(f"**Policy Evaluated:** `{report.policy_name}`  ")
        md.append(f"**Audit Timestamp:** {report.timestamp}  ")
        md.append(f"**Evaluation Engine:** {report.evaluation_engine}  ")
        md.append(f"**Overall Compliance Score:** **{report.overall_compliance_percentage}%**\n")

        md.append("## Executive Summary")
        summary_data = [
            ["Total Controls Evaluated", report.total_controls_evaluated],
            ["Fully Compliant", f"{report.compliant_count} (Pass)"],
            ["Partially Compliant", f"{report.partially_compliant_count} (Remediation Needed)"],
            ["Non-Compliant", f"{report.non_compliant_count} (Deficiency)"],
        ]
        md.append(tabulate(summary_data, headers=["Metric", "Result"], tablefmt="github"))
        md.append("\n---\n")

        md.append("## Control-by-Control Gap Assessment")
        for i, ca in enumerate(report.assessments, 1):
            badge = {
                ComplianceStatus.COMPLIANT: "[PASS] COMPLIANT",
                ComplianceStatus.PARTIALLY_COMPLIANT: "[WARN] PARTIALLY COMPLIANT",
                ComplianceStatus.NON_COMPLIANT: "[FAIL] NON-COMPLIANT",
                ComplianceStatus.NOT_APPLICABLE: "[N/A] NOT APPLICABLE"
            }.get(ca.status, str(ca.status))

            md.append(f"### {i}. `{ca.control_id}`: {ca.title} ({ca.framework_id})")
            md.append(f"- **Status:** `{badge}` (Confidence: {int(ca.confidence * 100)}%)")
            md.append(f"- **Auditor Finding:** {ca.findings}")
            
            if ca.relevant_clauses_cited:
                md.append(f"- **Clauses Cited:** {', '.join(ca.relevant_clauses_cited)}")
                
            if ca.gaps:
                md.append("- **Identified Deficiencies / Gaps:**")
                for g in ca.gaps:
                    md.append(f"  - {g}")
                    
            if ca.remediation_steps:
                md.append("- **Recommended Remediation Actions:**")
                for r in ca.remediation_steps:
                    md.append(f"  - {r}")
            md.append("")

        md.append("---\n*Report generated deterministically by GRC Control Cross-Mapper & Local RAG Assessor.*")
        return "\n".join(md)

    @staticmethod
    def to_json(report: PolicyAuditReport) -> str:
        return report.model_dump_json(indent=2)

    @staticmethod
    def crosswalk_to_terminal(cw: ControlWithCrosswalk) -> str:
        p = cw.primary_control
        out = []
        out.append(f"\n================================================================================")
        out.append(f"PRIMARY CONTROL: [{p.control_id}] {p.title}")
        out.append(f"Framework: {p.framework_id} | Category: {p.category}")
        out.append(f"Description: {p.description}")
        if p.guidance:
            out.append(f"Official Guidance: {p.guidance}")
        out.append(f"================================================================================\n")

        if not cw.mapped_controls:
            out.append("No mapped counterpart controls found.")
            return "\n".join(out)

        table_rows = []
        for mc in cw.mapped_controls:
            c = mc.control
            table_rows.append([
                c.control_id,
                c.framework_id,
                mc.mapping_type.value,
                f"{int(mc.confidence_score * 100)}%",
                mc.rationale[:60] + "..." if len(mc.rationale) > 60 else mc.rationale
            ])

        out.append(tabulate(
            table_rows,
            headers=["Target Control", "Framework", "Mapping Type", "Confidence", "Mapping Rationale"],
            tablefmt="grid"
        ))
        return "\n".join(out)
