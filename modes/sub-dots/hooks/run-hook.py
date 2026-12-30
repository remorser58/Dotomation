"""Native hook entry point for hosts without a POSIX shell."""
from pathlib import Path
import subprocess
import sys


tool = Path(__file__).resolve().parents[3] / "tools" / "subdots.py"
if not tool.is_file():
    print(f"subdots hook: missing {tool}", file=sys.stderr)
    print("{}")
else:
    sys.exit(subprocess.call([sys.executable, "-I", "-B", str(tool), "hook", *(sys.argv[1:] or ["doctor"])]))
