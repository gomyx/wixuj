"""wixuj - add vs copy for Dockerfiles, in Python"""
import sys

def run(args: list[str]) -> int:
    print("wixuj: add-vs-copy ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
