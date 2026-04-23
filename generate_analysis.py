#!/usr/bin/env python
"""Quick script to generate analysis artifacts"""

from legacy_system_analyst_agent import LegacySystemAnalyst

print("\n" + "="*70)
print("Running LegacySystem_Analyst - Generating Analysis Artifacts")
print("="*70 + "\n")

analyst = LegacySystemAnalyst('sqlite', {'database_path': 'banking.db'})
result = analyst.run_analysis()

print("\n" + "="*70)
print("ANALYSIS COMPLETE")
print("="*70)
print(f"✓ Report generated: {result.get('report_path', 'N/A')}")
print(f"✓ Diagram generated: {result.get('diagram_path', 'N/A')}")
print("="*70 + "\n")
