#!/usr/bin/env python3
"""Merge the DS-212j settings into Transmission's settings.json (daemon must be stopped).

usage: merge-settings.py settings.json settings-ds212j.json [password-file]
The daemon replaces the plain-text rpc-password by a salted hash when it starts.
"""
import json
import sys

target, ours = sys.argv[1:3]
with open(target) as f:
    settings = json.load(f)
with open(ours) as f:
    new = json.load(f)
if len(sys.argv) > 3:
    with open(sys.argv[3]) as f:
        new["rpc-password"] = f.read().strip()
for key, value in new.items():
    # 4.1 may write snake_case: do not leave both spellings in the file
    settings.pop(key.replace("-", "_"), None)
    settings[key] = value
# in-place write: keeps the owner and mode of the file
with open(target, "w") as f:
    json.dump(settings, f, indent=4, sort_keys=True)
    f.write("\n")
