import os
import subprocess
import sys


def _ensure_ready():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)

    try:
        import botprsocial as _mod
        if hasattr(_mod, "main"):
            return _mod
    except ImportError:
        pass

    if os.path.isfile(os.path.join(base_dir, "botprsocial_core.py")):
        import botprsocial_core as _core
        return _core

    if os.path.isfile(os.path.join(base_dir, "setup.py")) and os.path.isfile(os.path.join(base_dir, "botprsocial.cpp")):
        print("[*] Menyiapkan modul C++ (sekali saja)...")
        res = subprocess.run([sys.executable, "setup.py", "build_ext", "--inplace"], cwd=base_dir)
        if res.returncode == 0:
            import botprsocial as _mod
            if hasattr(_mod, "main"):
                return _mod

    print("[ERROR] Modul botprsocial belum tersedia. Jalankan: python setup.py build_ext --inplace")
    sys.exit(1)


if __name__ == "__main__":
    core = _ensure_ready()
    try:
        core.main()
    except KeyboardInterrupt:
        os.system("clear" if os.name != "nt" else "cls")
        sys.exit(0)
