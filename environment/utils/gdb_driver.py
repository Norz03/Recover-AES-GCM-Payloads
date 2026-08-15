"""Wrapper for programmatic gdb interactions."""
import subprocess

def run_gdb(target_bin: str, target_file: str) -> str:
    """Execute gdb and return the trace output."""
    return ""