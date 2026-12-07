from typing import List, Optional, Dict, Any, Set
from .models import Control, MappedControlDetail, ControlWithCrosswalk, MappingType
from .db import get_control_by_id, get_bidirectional_mappings, get_all_frameworks, DEFAULT_DB_PATH

class CrossFrameworkMapper:
    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path

    def get_crosswalk(self, control_id: str) -> Optional[ControlWithCrosswalk]:
        """
        Retrieves the primary control and all directly mapped counterpart
        controls across other frameworks with mapping type, rationale, and confidence.
        """
        primary = get_control_by_id(control_id, self.db_path)
        if not primary:
            return None

        raw_mappings = get_bidirectional_mappings(control_id, self.db_path)
        mapped_details = []
        seen_controls: Set[str] = set()

        for item in raw_mappings:
            ctrl: Control = item["control"]
            if ctrl.control_id in seen_controls or ctrl.control_id == control_id:
                continue
            seen_controls.add(ctrl.control_id)

            mapped_details.append(
                MappedControlDetail(
                    control=ctrl,
                    mapping_type=MappingType(item["mapping_type"]),
                    rationale=item["rationale"],
                    confidence_score=float(item["confidence_score"])
                )
            )

        return ControlWithCrosswalk(
            primary_control=primary,
            mapped_controls=mapped_details
        )

    def harmonize_controls(self, control_ids: List[str]) -> Dict[str, List[Control]]:
        """
        Given a list of controls (e.g. all ISO 27001 controls in an organization's scope),
        harmonizes them into complete coverage clusters grouped by target framework.
        """
        coverage: Dict[str, Dict[str, Control]] = {
            fw.framework_id: {} for fw in get_all_frameworks(self.db_path)
        }
        for default_fw in ("ISO27001", "NIST_CSF_V2", "SOC2_TSC", "DORA"):
            coverage.setdefault(default_fw, {})

        for cid in control_ids:
            primary = get_control_by_id(cid, self.db_path)
            if primary:
                coverage.setdefault(primary.framework_id, {})[primary.control_id] = primary

            cw = self.get_crosswalk(cid)
            if cw:
                for mc in cw.mapped_controls:
                    ctrl = mc.control
                    coverage.setdefault(ctrl.framework_id, {})[ctrl.control_id] = ctrl

        return {fw: list(ctrls.values()) for fw, ctrls in coverage.items()}
