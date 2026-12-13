import subprocess
import sys
from pathlib import Path

CHECKS = {
    "black": ["black", "--check", "--diff", "."],
    "flake8": ["flake8", "src", "--extend-ignore=CCR001"],
    "complexity": [
        "flake8",
        "src",
        "--max-cognitive-complexity=7",
        "--select=CCR001",
    ],
    "pyrefly": ["pyrefly", "check"],
    "vulture": ["vulture", "src", "vulture_whitelist.py"],
    "bandit": ["bandit", "-r", "src"],
    "pytest": [sys.executable, "-m", "pytest", "-q"],
}

TEST_CHECKS = {
    "vulture tests": ["vulture", "tests"],
    "vulture src + tests": ["vulture", "src", "tests", "vulture_whitelist.py"],
    "bandit tests": ["bandit", "-r", "tests"],
}


def run_check(report, name, command):
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = result.stdout.decode("utf-8", errors="replace")
    print(output, end="\n")
    with report.open("a", encoding="utf-8") as file:
        file.write(f"\n## {name}\n\n")
        file.write(f"Command: `{' '.join(command)}`\n\n")
        file.write(f"Exit code: {result.returncode}\n\n")
        file.write(f"```text\n{output.rstrip()}\n```\n")
    return result.returncode


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "after"
    diagnostic = mode in ("before", "parsed", "tests-before", "tests")
    if mode in ("tests-before", "tests"):
        checks = TEST_CHECKS.copy()
        if mode == "tests-before":
            checks["vulture src + tests"] = ["vulture", "src", "tests"]
    elif mode in ("before", "parsed", "after"):
        checks = CHECKS.copy()
        if mode in ("before", "parsed"):
            checks["vulture"] = ["vulture", "src"]
    else:
        checks = {mode: CHECKS[mode]}
    report_name = mode if diagnostic else "after"
    report = Path("reports") / f"{report_name}.md"
    report.parent.mkdir(exist_ok=True)
    if diagnostic or mode in ("black", "after"):
        report.write_text(f"# Static analysis: {report_name}\n", encoding="utf-8")
    exit_code = 0
    for name, command in checks.items():
        code = run_check(report, name, command)
        if code:
            exit_code = code
            if not diagnostic:
                break
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
