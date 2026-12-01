import argparse
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(description="Automation Testing - Selenium + POM")
    parser.add_argument("--only", help="pytest expression, e.g. valid_account")
    parser.add_argument("--headless", action="store_true")
    args = parser.parse_args()

    cmd = [sys.executable, "-m", "pytest", "-v", "tests"]
    if args.only:
        cmd.extend(["-k", args.only])
    # headless is controlled in config.yaml; this flag is kept for CLI compatibility.
    return subprocess.call(cmd)

if __name__ == "__main__":
    raise SystemExit(main())
