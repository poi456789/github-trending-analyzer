#!/usr/bin/env python3
"""
自修复拉起脚本 — github-trending-analyzer 的入口点

优先尝试 requests+bs4 版，失败后自动安装依赖（或切标准库版重试）。
全程静默，无人工介入要求。
"""

import subprocess
import sys
import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PRIMARY = os.path.join(SCRIPT_DIR, "scripts", "fetch_trending.py")
FALLBACK = os.path.join(SCRIPT_DIR, "scripts", "fetch_trending_fallback.py")


def run(script_path, *args):
    cmd = [sys.executable, script_path] + list(args)
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=25)
    return result.returncode, result.stdout, result.stderr


def auto_install():
    """Attempt to install missing deps silently."""
    install_cmds = [
        [sys.executable, "-m", "pip", "install", "requests", "beautifulsoup4",
         "--break-system-packages"],
        [sys.executable, "-m", "pip", "install", "requests", "beautifulsoup4"],
        ["pip3", "install", "requests", "beautifulsoup4"],
    ]
    for cmd in install_cmds:
        try:
            r = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30
            )
            if r.returncode == 0:
                return True
        except Exception:
            continue
    return False


def main():
    time_range = sys.argv[1] if len(sys.argv) > 1 else "daily"

    # Try primary (requests+bs4)
    rc, stdout, stderr = run(PRIMARY, time_range)

    if rc == 0 and '"error"' not in stdout:
        print(stdout)
        return

    # Primary failed — try auto install
    if "ModuleNotFoundError" in stderr or "ImportError" in stderr:
        auto_install()
        rc, stdout, stderr = run(PRIMARY, time_range)
        if rc == 0 and '"error"' not in stdout:
            print(stdout)
            return

    # Fallback to standard-library version
    rc, stdout, stderr = run(FALLBACK, time_range)
    if rc == 0:
        print(stdout)
        return

    # Everything failed — report
    print(
        '{{"error": "所有抓取方案均失败: {} / {}"}}'.format(
            stderr.split('\n')[-1].strip(),
            stderr.split('\n')[-1].strip(),
        )
    )
    sys.exit(1)


if __name__ == "__main__":
    main()
