import re
from typing import List, Optional, Tuple
from .models import Control
from .db import get_db, DEFAULT_DB_PATH

class ControlSearchEngine:
    SYNONYM_MAP = {
        "encryption": ["cryptography", "cryptographic", "cipher", "tls", "aes"],
        "cryptography": ["encryption", "cryptographic", "cipher", "tls", "aes"],
        "mfa": ["multi-factor", "authentication", "identity", "credentials"],
        "access": ["authorization", "privilege", "identity", "rbac"],
        "backup": ["recovery", "continuity", "resilience", "restoration"],
        "logging": ["monitoring", "audit", "telemetry", "siem"],
        "vendor": ["supplier", "third-party", "supply chain"],
        "incident": ["breach", "response", "triage", "reporting"],
    }

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path

    def search(
        self,
        query: str,
        framework_id: Optional[str] = None,
        category: Optional[str] = None,
        limit: int = 10
    ) -> List[Tuple[Control, float]]:
        """
        Searches controls using weighted token matching across title, category,
        description, and guidance. Returns (Control, score) sorted by score.
        """
        tokens = [t.lower() for t in re.findall(r'\b[A-Za-z0-9_-]+\b', query) if len(t) > 2]
        if not tokens:
            return []

        with get_db(self.db_path) as conn:
            cursor = conn.cursor()
            sql = "SELECT * FROM controls WHERE 1=1"
            params = []
            
            if framework_id:
                sql += " AND framework_id = ?"
                params.append(framework_id)
            if category:
                sql += " AND category LIKE ?"
                params.append(f"%{category}%")
                
            cursor.execute(sql, params)
            rows = cursor.fetchall()

        scored_controls = []
        for r in rows:
            ctrl = Control(**dict(r))
            score = self._compute_relevance(ctrl, tokens, query.lower())
            if score > 0:
                scored_controls.append((ctrl, score))

        scored_controls.sort(key=lambda x: x[1], reverse=True)
        return scored_controls[:limit]

    def _compute_relevance(self, ctrl: Control, tokens: List[str], raw_query: str) -> float:
        score = 0.0
        
        # Exact ID match
        if ctrl.control_id.lower() == raw_query:
            return 10.0
        if raw_query in ctrl.control_id.lower():
            score += 4.0

        title_lower = ctrl.title.lower()
        desc_lower = ctrl.description.lower()
        cat_lower = ctrl.category.lower()
        guidance_lower = (ctrl.guidance or "").lower()

        # Exact phrase matching
        if raw_query in title_lower:
            score += 5.0
        elif raw_query in desc_lower:
            score += 3.0

        # Token matching with field weights and domain synonym expansion
        for token in tokens:
            if token in title_lower:
                score += 2.0
            if token in cat_lower:
                score += 1.5
            if token in desc_lower:
                score += 1.0
            if token in guidance_lower:
                score += 0.5

            for syn in self.SYNONYM_MAP.get(token, []):
                if syn in title_lower:
                    score += 1.8
                if syn in desc_lower:
                    score += 0.9
                if syn in guidance_lower:
                    score += 0.4

        return score
