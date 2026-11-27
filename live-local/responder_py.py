from responder import run
from pathlib import Path

if __name__ == "__main__":
    run(Path(__file__).resolve().parent / "baseline", Path(__file__).resolve().parent / "runs" / "python", "PYTHON")
