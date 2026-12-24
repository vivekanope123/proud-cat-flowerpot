import os, shutil
base = os.path.dirname(os.path.abspath(__file__))
dest = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(dest, exist_ok=True)
path = os.path.join(dest, "entry.png")
shutil.copyfile(os.path.join(base, "entry.png"), path)
os.chmod(path, 0o644)
