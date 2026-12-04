from pathlib import Path
import subprocess, sys
ROOT = Path(__file__).resolve().parents[1]
CHECKS = ["resources.py", "sparse.py", "structural_bounds.py", "complete_bands.py", "seven_state_separation.py", "additional_audits.py", "exact_elimination.py", "verify_stored.py", "test_geometry.py"]
if __name__ == "__main__":
    for script in CHECKS:
        subprocess.run([sys.executable, str(ROOT / "src" / script)], cwd=ROOT, check=True)
    print("All exact geometry and certificate checks passed.")
