from typing import List, Optional, Dict, Any
from enum import Enum
from pydantic import BaseModel, Field

class MappingType(str, Enum):
    EXACT_EQUIVALENT = "EXACT_EQUIVALENT"
    STRONG_OVERLAP = "STRONG_OVERLAP"
    SUBSUMES = "SUBSUMES"
    PARTIAL_OVERLAP = "PARTIAL_OVERLAP"
    RELATED = "RELATED"

class ComplianceStatus(str, Enum):
    COMPLIANT = "COMPLIANT"
    PARTIALLY_COMPLIANT = "PARTIALLY_COMPLIANT"
    NON_COMPLIANT = "NON_COMPLIANT"
    NOT_APPLICABLE = "NOT_APPLICABLE"

class Framework(BaseModel):
    framework_id: str
    name: str
    version: str
    description: str
    authority: str

class Control(BaseModel):
    control_id: str
    framework_id: str
    category: str
    title: str
    description: str
    guidance: Optional[str] = None

class ControlMapping(BaseModel):
    source_control_id: str
    target_control_id: str
    mapping_type: MappingType
    rationale: str
    confidence_score: float = Field(ge=0.0, le=1.0)

class MappedControlDetail(BaseModel):
    control: Control
    mapping_type: MappingType
    rationale: str
    confidence_score: float

class ControlWithCrosswalk(BaseModel):
    primary_control: Control
    mapped_controls: List[MappedControlDetail] = []

class ControlAssessment(BaseModel):
    control_id: str
    framework_id: str
    title: str
    status: ComplianceStatus
    confidence: float = Field(ge=0.0, le=1.0)
    findings: str
    gaps: List[str] = []
    remediation_steps: List[str] = []
    relevant_clauses_cited: List[str] = []

class PolicyAuditReport(BaseModel):
    policy_name: str
    total_controls_evaluated: int
    compliant_count: int
    partially_compliant_count: int
    non_compliant_count: int
    overall_compliance_percentage: float
    assessments: List[ControlAssessment]
    evaluation_engine: str
    timestamp: str
