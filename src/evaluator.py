import os
import json
import re
import datetime
import requests
from typing import List, Optional, Dict, Any
from .models import (
    Control,
    ComplianceStatus,
    ControlAssessment,
    PolicyAuditReport
)
from .db import DEFAULT_DB_PATH
from .search import ControlSearchEngine
from .mapper import CrossFrameworkMapper

OLLAMA_API_URL = "http://localhost:11434/api/generate"
DEFAULT_OLLAMA_MODEL = "llama3.2"

class LocalRAGGapAssessor:
    def __init__(
        self,
        db_path: str = DEFAULT_DB_PATH,
        ollama_url: str = OLLAMA_API_URL,
        model: str = DEFAULT_OLLAMA_MODEL,
        force_offline: bool = False
    ):
        self.db_path = db_path
        self.ollama_url = ollama_url
        self.model = model
        self.force_offline = force_offline
        self.search_engine = ControlSearchEngine(db_path)
        self.mapper = CrossFrameworkMapper(db_path)

    def is_ollama_available(self) -> bool:
        if self.force_offline or os.environ.get("GRC_OFFLINE_MODE") == "1":
            return False
        try:
            res = requests.get("http://localhost:11434/api/tags", timeout=2)
            return res.status_code == 200
        except Exception:
            return False

    def assess_policy(
        self,
        policy_text: str,
        policy_name: str = "Corporate Information Security Policy",
        target_frameworks: Optional[List[str]] = None,
        max_controls_to_evaluate: int = 5
    ) -> PolicyAuditReport:
        """
        Retrieves matching framework controls and evaluates policy text against them.
        Uses local Ollama if available, otherwise executes deterministic evaluation.
        """
        candidate_results = self.search_engine.search(policy_text, limit=15)
        
        # Filter by target frameworks if specified
        filtered_candidates = []
        seen_ids = set()
        for ctrl, score in candidate_results:
            if target_frameworks and ctrl.framework_id not in target_frameworks:
                continue
            if ctrl.control_id not in seen_ids:
                seen_ids.add(ctrl.control_id)
                filtered_candidates.append(ctrl)

        # Expand with crosswalk mappings to ensure comprehensive coverage across frameworks
        expanded_candidates = list(filtered_candidates)
        for ctrl in filtered_candidates[:3]:
            cw = self.mapper.get_crosswalk(ctrl.control_id)
            if cw:
                for mc in cw.mapped_controls:
                    if target_frameworks and mc.control.framework_id not in target_frameworks:
                        continue
                    if mc.control.control_id not in seen_ids:
                        seen_ids.add(mc.control.control_id)
                        expanded_candidates.append(mc.control)

        controls_to_audit = expanded_candidates[:max_controls_to_evaluate]
        if not controls_to_audit and candidate_results:
            controls_to_audit = [c for c, _ in candidate_results[:max_controls_to_evaluate]]

        ollama_online = self.is_ollama_available()
        engine_used = f"Local Ollama ({self.model})" if ollama_online else "Deterministic Rule-Based Audit Engine (Offline)"

        assessments: List[ControlAssessment] = []
        compliant = 0
        partially = 0
        non_compliant = 0

        for ctrl in controls_to_audit:
            if ollama_online:
                assessment = self._evaluate_with_ollama(policy_text, ctrl)
            else:
                assessment = self._evaluate_deterministically(policy_text, ctrl)

            assessments.append(assessment)
            if assessment.status == ComplianceStatus.COMPLIANT:
                compliant += 1
            elif assessment.status == ComplianceStatus.PARTIALLY_COMPLIANT:
                partially += 1
            elif assessment.status == ComplianceStatus.NON_COMPLIANT:
                non_compliant += 1

        total = len(assessments)
        percentage = round(((compliant + (partially * 0.5)) / max(total, 1)) * 100, 2)

        return PolicyAuditReport(
            policy_name=policy_name,
            total_controls_evaluated=total,
            compliant_count=compliant,
            partially_compliant_count=partially,
            non_compliant_count=non_compliant,
            overall_compliance_percentage=percentage,
            assessments=assessments,
            evaluation_engine=engine_used,
            timestamp=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    def _evaluate_with_ollama(self, policy_text: str, control: Control) -> ControlAssessment:
        prompt = f"""You are an expert Lead GRC Auditor and Chartered Compliance Inspector.
Evaluate whether the following Organization Policy satisfies the specified Regulatory Control.

REGULATORY CONTROL:
ID: {control.control_id} ({control.framework_id})
Title: {control.title}
Category: {control.category}
Description: {control.description}
Official Guidance: {control.guidance or 'Standard compliance best practices'}

ORGANIZATION POLICY TEXT:
\"\"\"
{policy_text}
\"\"\"

Analyze the policy against the control strictly and objectively.
Return ONLY a valid JSON object with the following schema:
{{
  "status": "COMPLIANT" | "PARTIALLY_COMPLIANT" | "NON_COMPLIANT",
  "confidence": <float between 0.0 and 1.0>,
  "findings": "<1-2 sentence concise auditor finding>",
  "gaps": ["<specific gap 1 citing missing requirement>", "<specific gap 2>"],
  "remediation_steps": ["<remediation action 1>", "<remediation action 2>"],
  "relevant_clauses_cited": ["<clause reference 1>", "<clause reference 2>"]
}}
"""
        try:
            resp = requests.post(
                self.ollama_url,
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "format": "json",
                    "options": {"temperature": 0.1}
                },
                timeout=30
            )
            if resp.status_code == 200:
                body = resp.json().get("response", "{}")
                data = json.loads(body)
                status_str = data.get("status", "PARTIALLY_COMPLIANT").upper()
                if status_str not in ComplianceStatus.__members__:
                    status_str = "PARTIALLY_COMPLIANT"

                return ControlAssessment(
                    control_id=control.control_id,
                    framework_id=control.framework_id,
                    title=control.title,
                    status=ComplianceStatus(status_str),
                    confidence=float(data.get("confidence", 0.85)),
                    findings=data.get("findings", "Assessment completed via local LLM."),
                    gaps=data.get("gaps", []),
                    remediation_steps=data.get("remediation_steps", []),
                    relevant_clauses_cited=data.get("relevant_clauses_cited", [control.control_id])
                )
        except Exception:
            pass

        # Fallback to deterministic if Ollama generation encounters an exception
        return self._evaluate_deterministically(policy_text, control)

    def _evaluate_deterministically(self, policy_text: str, control: Control) -> ControlAssessment:
        policy_lower = policy_text.lower()
        title_lower = control.title.lower()
        desc_lower = control.description.lower()

        # Extract key control tokens in deterministic sorted order
        raw_terms = sorted(set(re.findall(r'\b[A-Za-z]{4,}\b', title_lower + " " + desc_lower)))
        stop_words = {
            "shall", "with", "from", "that", "this", "other", "their", "which", "based",
            "relevant", "appropriate", "into", "must", "have", "been", "such", "where",
            "when", "what", "them", "they", "these", "those", "needs", "need", "ensure",
            "ensuring", "rules", "established", "establishing", "implemented", "implementing",
            "defined", "defining", "associated", "modifies", "changes", "managed", "managing",
            "allocation", "restricted", "restricting", "protect", "protecting", "protection",
            "organization", "organizational", "entity", "system", "systems", "software",
            "information", "security", "control", "controls", "policy", "policies",
            "processes", "procedures", "effective", "timely", "regular", "periodic",
            "maintain", "including", "within", "across", "used", "using", "assets",
            "part", "measures", "aspects", "requirements", "business"
        }
        key_terms = [k for k in raw_terms if k not in stop_words]

        matched = [k for k in key_terms if k in policy_lower]
        coverage_ratio = len(matched) / max(len(key_terms), 1)

        gaps = []
        remediation = []

        if coverage_ratio >= 0.60:
            status = ComplianceStatus.COMPLIANT
            findings = f"Policy explicitly satisfies core requirements for {control.control_id} ({control.title})."
        elif coverage_ratio >= 0.25:
            status = ComplianceStatus.PARTIALLY_COMPLIANT
            missing = [k for k in key_terms if k not in matched][:3]
            findings = f"Policy addresses aspects of {control.title} but lacks formal specifications for {', '.join(missing)}."
            gaps.append(f"Missing explicit governance language for: {', '.join(missing)}")
            remediation.append(f"Incorporate specific provisions addressing {control.title} per {control.framework_id} standards.")
        else:
            status = ComplianceStatus.NON_COMPLIANT
            findings = f"Policy provides insufficient coverage for {control.control_id} requirements."
            gaps.append(f"Unaddressed control mandate: {control.title}")
            remediation.append(f"Draft dedicated control chapter fulfilling {control.control_id} ({control.description[:100]}...).")

        return ControlAssessment(
            control_id=control.control_id,
            framework_id=control.framework_id,
            title=control.title,
            status=status,
            confidence=round(min(0.70 + (coverage_ratio * 0.25), 0.95), 2),
            findings=findings,
            gaps=gaps,
            remediation_steps=remediation,
            relevant_clauses_cited=[control.control_id]
        )
