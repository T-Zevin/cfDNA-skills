#!/usr/bin/env python3
"""Run the shared deterministic FASTQ QC implementation for this Route Pack."""

from pathlib import Path
import runpy


TARGET = Path(__file__).resolve().parents[3] / "screening-fragmentomics-wgs" / "workflow" / "bin" / "fastq_qc.py"
runpy.run_path(str(TARGET), run_name="__main__")
