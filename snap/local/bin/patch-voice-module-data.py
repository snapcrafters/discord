#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["asarPy"]
# ///
"""Use the same writable module-data directory for recording, read and delete."""

from pathlib import Path
import sys
import tempfile

import asarPy


archive = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as tmp:
    contents = Path(tmp) / "core"
    asarPy.extract_asar(archive, contents)
    bundle = contents / "bundle.js"
    source = bundle.read_bytes()
    original = b"function getModulePath(){return global.moduleDataPath??global.modulePath}"
    patched = (
        b"function getModulePath(){return process.env.DISCORD_MODULE_DATA_DIR"
        b"??global.moduleDataPath??global.modulePath}"
    )
    if source.count(original) != 1:
        raise SystemExit("Could not uniquely identify the Discord file-manager module-data getter")
    bundle.write_bytes(source.replace(original, patched))
    asarPy.pack_asar(contents, archive)
