#!/usr/bin/env python3
"""Run product tests; an empty suite is not successful validation."""
from pathlib import Path
import sys
import unittest

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
if not (root / "tests").is_dir():
    raise SystemExit("No application tests exist; scaffold is not validated")
suite = unittest.defaultTestLoader.discover(str(root / "tests"))
if suite.countTestCases() == 0:
    raise SystemExit("No application tests discovered; scaffold is not validated")
result = unittest.TextTestRunner(verbosity=2).run(suite)
if result.testsRun <= len(result.skipped) + len(result.expectedFailures):
    raise SystemExit("No passing application tests executed; skipped/expected failures do not validate the product")
raise SystemExit(0 if result.wasSuccessful() else 1)
