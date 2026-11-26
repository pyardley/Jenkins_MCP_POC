"""Apply one FAILURE_MODE to a workspace copy of sample-app."""

import argparse
import shutil
from pathlib import Path

MODES = (
    "none",
    "test_failure",
    "compile_error",
    "buried_error",
    "flaky",
    "missing_config",
)


def apply_mode(mode, workspace):
    root = Path(workspace)
    app_dir = root / "src" / "sample_app"
    if not app_dir.is_dir():
        raise SystemExit("workspace does not look like sample-app: %s" % root)
    if mode not in MODES:
        raise SystemExit("unknown FAILURE_MODE: %s" % mode)

    calculator = app_dir / "calculator.py"
    variants = root / "variants"
    env_path = root / ".failure_env"
    if mode == "test_failure":
        shutil.copyfile(variants / "calculator_wrong.py", calculator)
        env_path.write_text("", encoding="utf-8")
    elif mode == "compile_error":
        shutil.copyfile(variants / "calculator_syntax.py", calculator)
        env_path.write_text("", encoding="utf-8")
    elif mode == "buried_error":
        env_path.write_text("BURIED_NOISE=1\n", encoding="utf-8")
    elif mode == "flaky":
        env_path.write_text("FLAKY_SEED=7\n", encoding="utf-8")
    elif mode == "missing_config":
        config = root / "config" / "settings.toml"
        if config.exists():
            config.unlink()
        env_path.write_text("", encoding="utf-8")
    else:
        env_path.write_text("", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", required=True)
    parser.add_argument("--workspace", required=True)
    args = parser.parse_args()
    apply_mode(args.mode, args.workspace)


if __name__ == "__main__":
    main()
