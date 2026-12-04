from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
def reference_models():
    """Return the two supplied parameter-model libraries."""
    return ROOT.parent / "interaction_separations", ROOT.parent / "memory_capacity"
