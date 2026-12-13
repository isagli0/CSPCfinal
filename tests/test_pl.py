from pathlib import Path
import pandas as pd
import subprocess  # run scripts
import shutil  # copy files
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]  # project root (one folder up from tests/)
RAW_DATA = PROJECT_ROOT / "data" / "raw" / "AirQualityUCI.csv"
CLEAN_DATA = PROJECT_ROOT / "data" / "processed" / "air_quality_clean.csv"
CLEAN_SCRIPT = PROJECT_ROOT / "src" / "clean.py"
FIT_SCRIPT = PROJECT_ROOT / "src" / "fit.py"
EXPECTED_RESULTS = [
    "fit_summary.csv",
    "stats_tests.csv",
    "fig_concentrations.png",
    "fig_series.png",
    "fig_fit.png",
    "fig_errors.png",
]


def test_scripts_and_raw_data_exist():
    assert RAW_DATA.exists(), f"Missing raw dataset: {RAW_DATA}"
    assert CLEAN_SCRIPT.exists(), f"Missing clean script: {CLEAN_SCRIPT}"
    assert FIT_SCRIPT.exists(), f"Missing fit script: {FIT_SCRIPT}"


def test_clean_genvalid(tmp_path):  # run clean.py in isolated temp sandbox
    raw_dst = tmp_path / "data" / "raw" / "AirQualityUCI.csv"
    raw_dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(RAW_DATA, raw_dst)
    subprocess.run([sys.executable, str(CLEAN_SCRIPT)], check=True, cwd=tmp_path)

    cleaned_dst = tmp_path / "data" / "processed" / "air_quality_clean.csv"
    assert cleaned_dst.exists() and cleaned_dst.stat().st_size > 0, (
        f"Missing or empty cleaned dataset: {cleaned_dst}"
    )
    df = pd.read_csv(cleaned_dst)
    assert not df.empty
    assert "t" in df.columns


def test_fit_genvalid(tmp_path):  # run fit.py in isolated temp sandbox and check outputs
    cleaned_dst = tmp_path / "data" / "processed" / "air_quality_clean.csv"
    cleaned_dst.parent.mkdir(parents=True, exist_ok=True)

    if CLEAN_DATA.exists():
        shutil.copy2(CLEAN_DATA, cleaned_dst)
    else:  # generate cleaned data inside sandbox when missing
        raw_dst = tmp_path / "data" / "raw" / "AirQualityUCI.csv"
        raw_dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAW_DATA, raw_dst)
        subprocess.run([sys.executable, str(CLEAN_SCRIPT)], check=True, cwd=tmp_path)

    subprocess.run([sys.executable, str(FIT_SCRIPT)], check=True, cwd=tmp_path)

    results_dir = tmp_path / "results"
    for name in EXPECTED_RESULTS:
        out_file = results_dir / name
        assert out_file.exists(), f"Missing output: {out_file}"

    assert not pd.read_csv(results_dir / "fit_summary.csv").empty
    assert not pd.read_csv(results_dir / "stats_tests.csv").empty