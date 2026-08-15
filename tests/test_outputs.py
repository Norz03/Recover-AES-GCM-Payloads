"""Verification suite for AES-GCM recovery via gdb and Valgrind."""

import json
from pathlib import Path

OUTPUT_PATH = Path("/app/output/recovered.json")

def test_recovered_json_exists():
    """Verify that the Python script successfully generated the required JSON output."""
    assert OUTPUT_PATH.exists(), "recovered.json was not created in /app/output/"

def test_recovered_json_schema():
    """Verify the JSON output conforms to the required fields and types."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    assert "decrypted_payload" in data, "Missing 'decrypted_payload' key."
    assert "valgrind_errors" in data, "Missing 'valgrind_errors' key."
    assert isinstance(data["decrypted_payload"], str)
    assert isinstance(data["valgrind_errors"], int)

def test_valgrind_errors_detected():
    """Verify that the script accurately drove Valgrind and parsed memory faults."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    assert data["valgrind_errors"] > 0, "Script failed to detect Valgrind memory errors."

def test_decrypted_payload_accuracy():
    """Verify the AES-GCM payload was correctly decrypted."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    # In a real setup, this matches the string you encrypt into your dummy corrupt.png
    expected_substring = "CRITICAL_INCIDENT_DATA"
    assert expected_substring in data["decrypted_payload"], "Decrypted payload does not match expected output."