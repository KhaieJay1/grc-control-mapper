import pytest
import os
import sys

# Ensure src is on sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import DEFAULT_DB_PATH, get_mapping_stats

@pytest.fixture(scope="session")
def db_path():
    assert os.path.exists(DEFAULT_DB_PATH), f"Database must exist at {DEFAULT_DB_PATH}"
    return DEFAULT_DB_PATH

@pytest.fixture
def sample_access_policy():
    return """
    All users must authenticate using Multi-Factor Authentication (MFA) via FIDO2 hardware keys.
    Role-Based Access Control (RBAC) enforces least privilege. Direct production SSH access is prohibited;
    administrative access requires Privileged Access Management (PAM) with quarterly access recertifications.
    """

@pytest.fixture
def sample_encryption_policy():
    return """
    All data at rest is encrypted using AES-256 with keys stored in FIPS 140-2 Level 3 HSMs.
    Data in transit mandates TLS 1.3 across all public endpoints and internal service communication.
    Cryptographic keys are rotated automatically every 365 days.
    """
