import argparse
import hashlib
import json
from pathlib import Path

BASELINE_FILE = Path("baseline.json")

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()

def create_baseline(target: Path) -> None:
    if not target.is_file():
        raise FileNotFoundError(f"Not a file: {target}")
    data = {"file": str(target.resolve()), "sha256": sha256_file(target)}
    BASELINE_FILE.write_text(json.dumps(data, indent=4), encoding="utf-8")
    print(f"Baseline saved to {BASELINE_FILE}")
    print(f"SHA-256: {data['sha256']}")

def verify_baseline() -> None:
    if not BASELINE_FILE.exists():
        raise FileNotFoundError("baseline.json not found. Create a baseline first.")
    data = json.loads(BASELINE_FILE.read_text(encoding="utf-8"))
    target = Path(data["file"])
    if not target.is_file():
        print("RESULT: FILE MISSING")
        return
    current_hash = sha256_file(target)
    if current_hash == data["sha256"]:
        print("RESULT: UNCHANGED — file matches the saved baseline.")
    else:
        print("RESULT: MODIFIED — file does not match the saved baseline.")
        print(f"Saved:   {data['sha256']}")
        print(f"Current: {current_hash}")

def main():
    parser = argparse.ArgumentParser(description="Monitor a file using SHA-256 hashes.")
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("baseline", help="Save the current file hash.")
    create.add_argument("file", type=Path)
    commands.add_parser("verify", help="Compare the file with the saved baseline.")
    args = parser.parse_args()
    if args.command == "baseline":
        create_baseline(args.file)
    else:
        verify_baseline()

if __name__ == "__main__":
    main()
