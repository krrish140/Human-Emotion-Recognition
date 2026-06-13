"""Convenience launcher for the package.

Run with `python emotion_detector.py [args]` which forwards to the package CLI.
Example: `python emotion_detector.py --help` or `python emotion_detector.py path/to/image.jpg`
"""
import runpy
import sys

if __name__ == "__main__":
    # Forward execution to the package CLI module so relative imports work.
    # Arguments are preserved, so help or other flags behave normally.
    runpy.run_module("src.cli", run_name="__main__")
