import subprocess
import sys
import os

def build():
    print("Building CheatChecker v7.0.0 executable using PyInstaller...")
    # Change to root dir
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    os.chdir(root_dir)

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm",
        "--onedir",
        "--windowed",
        "--name", "CheatChecker_v7",
        "--add-data", f"assets{os.pathsep}assets",
        "--add-data", f"locales{os.pathsep}locales",
        "--add-data", f"ui/styles{os.pathsep}ui/styles",
        "main.py"
    ]

    try:
        subprocess.run(cmd, check=True)
        print("Build successful. Output in cheatchecker_v7/dist/CheatChecker_v7/")
    except subprocess.CalledProcessError as e:
        print(f"Build failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    build()
