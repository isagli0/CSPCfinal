rule all:
    input:
        "results/fit_summary.csv",
        "results/stats_tests.csv",
        "results/fig_series.png",
        "results/fig_fit.png",
        "results/fig_errors.png",
        "results/fig/concentrations.png"

rule clean_data:
    input:
        "data/raw/AirQualityUCI.csv"
    output:
        "data/processed/air_quality_clean.csv"
    shell:
        "python src/clean.py"

rule fit_models:
    input:
        "data/processed/air_quality_clean.csv"
    output:
        "results/fit_summary.csv",
        "results/stats_tests.csv",
        "results/fig_series.png",
        "results/fig_fit.png",
        "results/fig_errors.png"
    shell:
        "PYTHONPATH=src python src/fit.py"