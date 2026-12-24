import os
import sys

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)

    core = None
    try:
        import botprsocial as _mod
        if hasattr(_mod, "main"):
            core = _mod
    except ImportError:
        pass

    if core is None:
        import botprsocial_core as core

    try:
        core.main()
    except KeyboardInterrupt:
        os.system("clear" if os.name != "nt" else "cls")
        sys.exit(0)
