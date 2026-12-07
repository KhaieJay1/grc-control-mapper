import subprocess
import sys
import os

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_cli(*args):
    cmd = [sys.executable, "-m", "src.cli"] + list(args)
    res = subprocess.run(
        cmd,
        cwd=PROJECT_DIR,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )
    return res

def test_cli_stats():
    res = run_cli("stats")
    assert res.returncode == 0
    assert "Total Frameworks: 13" in res.stdout
    assert "Total Controls:   154" in res.stdout
    assert "Total Cross-Walk Mappings: 155" in res.stdout

def test_cli_frameworks():
    res = run_cli("frameworks")
    assert res.returncode == 0
    assert "ISO27001" in res.stdout
    assert "NIST_CSF_V2" in res.stdout
    assert "SOC2_TSC" in res.stdout
    assert "DORA" in res.stdout

def test_cli_map():
    res = run_cli("map", "ISO-A.5.15")
    assert res.returncode == 0
    assert "Access control" in res.stdout
    assert "NIST-PR.AA-05" in res.stdout
    assert "SOC2-CC6.1" in res.stdout
    assert "DORA-Art.9" in res.stdout

def test_cli_search():
    res = run_cli("search", "encryption")
    assert res.returncode == 0
    assert "Found" in res.stdout
    assert "SOC2-CC6.7" in res.stdout

def test_cli_assess_markdown():
    policy_path = os.path.join(PROJECT_DIR, "sample_policies", "encryption_key_management.md")
    res = run_cli("assess", "--policy", policy_path, "--output", "markdown", "--offline")
    assert res.returncode == 0
    assert "GRC Policy Compliance & Gap Assessment Report" in res.stdout
    assert "Executive Summary" in res.stdout
