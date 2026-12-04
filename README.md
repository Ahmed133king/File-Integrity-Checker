# File Integrity Checker

A small Python command-line utility that calculates SHA-256 hashes and checks whether a file has changed since a baseline was recorded.

## Features
- Calculates SHA-256 incrementally (works with larger files).
- Saves a baseline in `baseline.json`.
- Reports whether the monitored file is unchanged, modified, or missing.

## Requirements
- Python 3.8+
- No third-party packages.

## Run
```bash
python main.py baseline sample.txt
python main.py verify
```

To test it, edit `sample.txt` after creating the baseline, then run `python main.py verify` again.

## Security note
This is a learning/demo tool. Keep the baseline file protected: an attacker who can change both the monitored file and the baseline may defeat this simple check. Use only on files you own or are authorized to monitor.
