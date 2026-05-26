"""Build the Plagiarism Detector as a standalone desktop application.

Usage:
  python build_app.py          # build for current platform
  python build_app.py --clean  # remove build artifacts
  python build_app.py --icon path/to/icon.png  # build with custom icon
"""

import os
import sys
import shutil
import subprocess
import platform
from pathlib import Path

HERE = Path(__file__).parent
APP_NAME = "PlagiarismDetector"


def find_package_path(package_name: str) -> str:
    import importlib
    mod = importlib.import_module(package_name)
    return str(Path(mod.__file__).parent)


def build(icon_path: str | None = None):
    if shutil.which("pyinstaller") is None:
        print("PyInstaller not found. Install it with: pip install pyinstaller")
        sys.exit(1)

    # Ensure NLTK data is downloaded so it gets bundled
    import nltk
    try:
        nltk.data.find("tokenizers/punkt_tab/english")
    except LookupError:
        nltk.download("punkt_tab")

    nltk_data_dir = os.path.expanduser("~/nltk_data")

    streamlit_dir = find_package_path("streamlit")

    system = platform.system()
    extras = []

    if system == "Darwin":
        extras += ["--windowed"]

        if icon_path:
            extras += ["--icon", icon_path]
        else:
            # macOS needs the app.bindle identifier
            extras += ["--osx-bundle-identifier", "com.plagiarismdetector.app"]

    elif system == "Windows":
        extras += ["--windowed", "--uac-admin"]
        if icon_path:
            extras += ["--icon", icon_path]

    cmd = [
        "pyinstaller",
        "--clean",
        "--noconfirm",
        "--name",
        APP_NAME,
        "--add-data",
        f"{HERE / 'app.py'}{os.pathsep}.",
        "--add-data",
        f"{nltk_data_dir}{os.pathsep}nltk_data",
        "--add-data",
        f"{streamlit_dir}/static{os.pathsep}streamlit/static",
        "--add-data",
        f"{streamlit_dir}/proto{os.pathsep}streamlit/proto",
        # Streamlit hidden imports
        "--hidden-import",
        "streamlit.web.server.starlette.starlette_gzip_middleware",
        "--hidden-import",
        "streamlit.web.server.starlette.starlette_app",
        "--hidden-import",
        "streamlit.web.server.starlette.starlette_routes",
        "--hidden-import",
        "streamlit.runtime.caching",
        "--hidden-import",
        "streamlit.runtime.metrics_util",
        "--collect-all",
        "streamlit",
        "--collect-all",
        "nltk",
        "--collect-all",
        "sklearn",
        "--collect-all",
        "pandas",
        "--collect-all",
        "plotly",
        "--collect-all",
        "beautifulsoup4",
        "--collect-all",
        "pywebview",
    ] + extras + [str(HERE / "desktop_app.py")]

    if (HERE / ".env").exists():
        cmd += ["--add-data", f"{HERE / '.env'}{os.pathsep}."]

    env = os.environ.copy()

    print(f"Building {APP_NAME} for {system}...")
    result = subprocess.run(cmd, env=env, cwd=HERE)

    if result.returncode != 0:
        print("Build failed!")
        sys.exit(1)

    print(f"\nBuild complete!")
    print(f"  App location: {HERE / 'dist' / APP_NAME}")
    if system == "Darwin":
        print(f"  App bundle:   {HERE / 'dist' / f'{APP_NAME}.app'}")
    print("\nThe application is self-contained and ready to distribute.")


def clean():
    paths_to_remove = [
        HERE / "build",
        HERE / "dist",
        HERE / f"{APP_NAME}.spec",
        HERE / "__pycache__",
    ]
    for p in paths_to_remove:
        if p.exists():
            if p.is_dir():
                shutil.rmtree(p, ignore_errors=True)
            else:
                p.unlink()
    print("Cleaned build artifacts.")


if __name__ == "__main__":
    icon = None
    if "--clean" in sys.argv:
        clean()
        sys.exit(0)

    args = [a for a in sys.argv[1:] if a != "--clean"]
    for i, a in enumerate(args):
        if a == "--icon" and i + 1 < len(args):
            icon = args[i + 1]

    build(icon)
