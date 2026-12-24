import os
import subprocess
import sys

def _ensure_compiled():
    try:
        import botprsocial as _mod
        if hasattr(_mod, "main"):
            return
    except ImportError:
        pass
    base_dir = os.path.dirname(os.path.abspath(__file__))
    print("[*] Menyiapkan modul C++ (sekali saja)...")
    res = subprocess.run([sys.executable, "setup.py", "build_ext", "--inplace"], cwd=base_dir)
    if res.returncode != 0:
        sys.exit(1)

if __name__ == "__main__":
    _ensure_compiled()
    import botprsocial as core
    try:
        core.main()
    except KeyboardInterrupt:
        os.system("clear" if os.name != "nt" else "cls")
        sys.exit(0)
