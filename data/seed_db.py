import os
import json
import sys

# Ensure src is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import init_db, insert_framework, insert_control, insert_mapping, get_mapping_stats, DEFAULT_DB_PATH
from src.models import Framework, Control, ControlMapping, MappingType

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "raw")


def load_frameworks_manifest():
    manifest_path = os.path.join(DATA_DIR, "frameworks.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        return json.load(f)


def seed(db_path: str = DEFAULT_DB_PATH):
    print(f"Initializing database at: {db_path}")
    init_db(db_path)

    manifest = load_frameworks_manifest()

    # 1. Insert Frameworks
    for item in manifest:
        fw = Framework(
            framework_id=item["framework_id"],
            name=item["name"],
            version=item["version"],
            description=item["description"],
            authority=item["authority"],
        )
        insert_framework(fw, db_path)
    print(f"Seeded {len(manifest)} frameworks.")

    # 2. Insert Controls from JSON files
    total_ctrls = 0
    for item in manifest:
        cf = item["controls_file"]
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

    print(f"Seeded {total_ctrls} controls across all {len(manifest)} frameworks.")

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
                    confidence_score=m["confidence_score"],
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
