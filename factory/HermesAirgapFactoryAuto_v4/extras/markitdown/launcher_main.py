"""__main__.py of bin\\markitdown.exe: hands over to extras\\markitdown\\cli.py in the same payload."""
import os
import runpy
import sys

payload = os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0])))
runpy.run_path(os.path.join(payload, "extras", "markitdown", "cli.py"), run_name="__main__")
