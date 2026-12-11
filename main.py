import importlib.util
import os
import sys

SRC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

_src_main_path = os.path.join(SRC_DIR, "main.py")
_spec = importlib.util.spec_from_file_location("src_main", _src_main_path)
_module = importlib.util.module_from_spec(_spec)
assert _spec is not None and _spec.loader is not None
_spec.loader.exec_module(_module)

app = _module.app
