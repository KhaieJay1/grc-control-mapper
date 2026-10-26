import os
import json
import sys

# Ensure src is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import init_db, insert_framework, insert_control, insert_mapping, get_mapping_stats, DEFAULT_DB_PATH
from src.models import Framework, Control, ControlMapping, MappingType

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")

FRAMEWORKS_DEF = [
    Framework(
        framework_id="ISO27001",
        name="ISO/IEC 27001:2022",
        version="2022",
        description="International standard for Information Security Management Systems (ISMS) Annex A security controls.",
        authority="International Organization for Standardization (ISO) / IEC"
    ),
    Framework(
        framework_id="NIST_CSF_V2",
        name="NIST Cybersecurity Framework 2.0",
        version="2.0",
        description="National Institute of Standards and Technology Cybersecurity Framework across 6 core functions.",
        authority="NIST (U.S. Department of Commerce)"
    ),
    Framework(
        framework_id="SOC2_TSC",
        name="AICPA SOC 2 Type II Trust Services Criteria",
        version="2022",
        description="AICPA criteria for evaluating internal controls related to Security, Availability, and Confidentiality.",
        authority="American Institute of Certified Public Accountants (AICPA)"
    ),
    Framework(
        framework_id="DORA",
        name="Digital Operational Resilience Act (EU 2022/2554)",
        version="2022/2554",
        description="European Union regulation on digital operational resilience for the financial sector.",
        authority="European Parliament and Council of the European Union"
    )
]

def seed(db_path: str = DEFAULT_DB_PATH):
    print(f"Initializing database at: {db_path}")
    init_db(db_path)
    
    # 1. Insert Frameworks
    for fw in FRAMEWORKS_DEF:
        insert_framework(fw, db_path)
    print(f"Seeded {len(FRAMEWORKS_DEF)} frameworks.")

    # 2. Insert Controls from JSON files
    control_files = [
        "iso27001_2022.json",
        "nist_csf_v2.json",
        "soc2_tsc_2022.json",
        "dora_eu_2022_2554.json"
    ]
    
    total_ctrls = 0
    for cf in control_files:
        fp = os.path.join(DATA_DIR, cf)
        if not os.path.exists(fp):
            print(f"Warning: file {fp} does not exist.")
            continue
        with open(fp, "r", encoding="utf-8") as f:
            items = json.load(f)
            for it in items:
                c = Control(**it)
                insert_control(c, db_path)
                total_ctrls += 1

    print(f"Seeded {total_ctrls} controls across all 4 frameworks.")

    # 3. Insert Mappings
    mappings_file = os.path.join(DATA_DIR, "crosswalk_mappings.json")
    if os.path.exists(mappings_file):
        with open(mappings_file, "r", encoding="utf-8") as f:
            map_items = json.load(f)
            for m in map_items:
                cm = ControlMapping(
                    source_control_id=m["source_control_id"],
                    target_control_id=m["target_control_id"],
                    mapping_type=MappingType(m["mapping_type"]),
                    rationale=m["rationale"],
                    confidence_score=m["confidence_score"]
                )
                insert_mapping(cm, db_path)
        print(f"Seeded {len(map_items)} cross-framework mappings.")

    stats = get_mapping_stats(db_path)
    print("\n--- Seeding Summary Statistics ---")
    print(f"Total Frameworks: {stats['total_frameworks']}")
    print(f"Total Controls: {stats['total_controls']}")
    print(f"Total Mappings: {stats['total_mappings']}")
    print("Controls per Framework:", stats['controls_per_framework'])
    print("Mappings per Type:", stats['mappings_per_type'])

if __name__ == "__main__":
    seed()
