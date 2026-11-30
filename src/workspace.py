# Obsidian (v3.0.9) — Portable Workspace Helper (build ef1e479d)
import json
import os
import platform

APP_METADATA = {
    "name": "Obsidian",
    "version": "v3.0.9",
    "build_id": "ef1e479d",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
