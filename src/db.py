import sqlite3
import os
from contextlib import contextmanager
from typing import List, Optional, Dict, Any
from .models import Framework, Control, ControlMapping, MappingType

DEFAULT_DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "grc_knowledge_base.db"
)

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS frameworks (
    framework_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    version TEXT NOT NULL,
    description TEXT,
    authority TEXT
);

CREATE TABLE IF NOT EXISTS controls (
    control_id TEXT PRIMARY KEY,
    framework_id TEXT NOT NULL,
    category TEXT NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    guidance TEXT,
    FOREIGN KEY (framework_id) REFERENCES frameworks (framework_id)
);

CREATE TABLE IF NOT EXISTS control_mappings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_control_id TEXT NOT NULL,
    target_control_id TEXT NOT NULL,
    mapping_type TEXT NOT NULL,
    rationale TEXT NOT NULL,
    confidence_score REAL NOT NULL,
    FOREIGN KEY (source_control_id) REFERENCES controls (control_id),
    FOREIGN KEY (target_control_id) REFERENCES controls (control_id),
    UNIQUE(source_control_id, target_control_id)
);

CREATE INDEX IF NOT EXISTS idx_controls_framework ON controls(framework_id);
CREATE INDEX IF NOT EXISTS idx_controls_category ON controls(category);
CREATE INDEX IF NOT EXISTS idx_mappings_source ON control_mappings(source_control_id);
CREATE INDEX IF NOT EXISTS idx_mappings_target ON control_mappings(target_control_id);
"""

@contextmanager
def get_db(db_path: str = DEFAULT_DB_PATH):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db(db_path: str = DEFAULT_DB_PATH):
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.executescript(SCHEMA_SQL)
        conn.commit()

def insert_framework(framework: Framework, db_path: str = DEFAULT_DB_PATH):
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT OR REPLACE INTO frameworks (framework_id, name, version, description, authority)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                framework.framework_id,
                framework.name,
                framework.version,
                framework.description,
                framework.authority
            )
        )
        conn.commit()

def insert_control(control: Control, db_path: str = DEFAULT_DB_PATH):
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT OR REPLACE INTO controls (control_id, framework_id, category, title, description, guidance)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                control.control_id,
                control.framework_id,
                control.category,
                control.title,
                control.description,
                control.guidance
            )
        )
        conn.commit()

def insert_mapping(mapping: ControlMapping, db_path: str = DEFAULT_DB_PATH):
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT OR REPLACE INTO control_mappings 
            (source_control_id, target_control_id, mapping_type, rationale, confidence_score)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                mapping.source_control_id,
                mapping.target_control_id,
                mapping.mapping_type.value if hasattr(mapping.mapping_type, 'value') else mapping.mapping_type,
                mapping.rationale,
                mapping.confidence_score
            )
        )
        conn.commit()

def get_control_by_id(control_id: str, db_path: str = DEFAULT_DB_PATH) -> Optional[Control]:
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM controls WHERE control_id = ?", (control_id,))
        row = cursor.fetchone()
        if not row:
            return None
        return Control(**dict(row))

def get_all_frameworks(db_path: str = DEFAULT_DB_PATH) -> List[Framework]:
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM frameworks ORDER BY framework_id")
        return [Framework(**dict(r)) for r in cursor.fetchall()]

def get_controls_by_framework(framework_id: str, db_path: str = DEFAULT_DB_PATH) -> List[Control]:
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM controls WHERE framework_id = ? ORDER BY control_id",
            (framework_id,)
        )
        return [Control(**dict(r)) for r in cursor.fetchall()]

def get_bidirectional_mappings(control_id: str, db_path: str = DEFAULT_DB_PATH) -> List[Dict[str, Any]]:
    """
    Retrieves all mappings where control_id is either source or target.
    Returns details of the counterpart control, mapping type, rationale, and score.
    """
    with get_db(db_path) as conn:
        cursor = conn.cursor()
        
        # When control_id is the source
        cursor.execute(
            """
            SELECT 
                c.control_id, c.framework_id, c.category, c.title, c.description, c.guidance,
                m.mapping_type, m.rationale, m.confidence_score, 'OUTGOING' as direction
            FROM control_mappings m
            JOIN controls c ON m.target_control_id = c.control_id
            WHERE m.source_control_id = ?
            UNION
            SELECT 
                c.control_id, c.framework_id, c.category, c.title, c.description, c.guidance,
                m.mapping_type, m.rationale, m.confidence_score, 'INCOMING' as direction
            FROM control_mappings m
            JOIN controls c ON m.source_control_id = c.control_id
            WHERE m.target_control_id = ?
            ORDER BY confidence_score DESC
            """,
            (control_id, control_id)
        )
        rows = cursor.fetchall()
        
        results = []
        for r in rows:
            c_dict = {
                "control": Control(
                    control_id=r["control_id"],
                    framework_id=r["framework_id"],
                    category=r["category"],
                    title=r["title"],
                    description=r["description"],
                    guidance=r["guidance"]
                ),
                "mapping_type": r["mapping_type"],
                "rationale": r["rationale"],
                "confidence_score": r["confidence_score"],
                "direction": r["direction"]
            }
            results.append(c_dict)
        return results

def get_mapping_stats(db_path: str = DEFAULT_DB_PATH) -> Dict[str, Any]:
    with get_db(db_path) as conn:
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM frameworks")
        fw_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM controls")
        ctrl_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM control_mappings")
        map_count = c.fetchone()[0]
        
        c.execute("SELECT framework_id, COUNT(*) FROM controls GROUP BY framework_id")
        per_fw = dict(c.fetchall())
        
        c.execute("SELECT mapping_type, COUNT(*) FROM control_mappings GROUP BY mapping_type")
        per_type = dict(c.fetchall())
        
        return {
            "total_frameworks": fw_count,
            "total_controls": ctrl_count,
            "total_mappings": map_count,
            "controls_per_framework": per_fw,
            "mappings_per_type": per_type
        }
