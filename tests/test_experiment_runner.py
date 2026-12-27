import json

from sklearn.datasets import load_breast_cancer

from neuroforge.core.experiment import ExperimentConfig
from neuroforge.experiment_runner import UnifiedExperimentRunner


def test_unified_runner(tmp_path):
    dataset = load_breast_cancer()

    config = ExperimentConfig(
        experiment_name="neuroforge-integration-test",
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=8,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    output_file = tmp_path / "experiment.json"

    runner = UnifiedExperimentRunner(config)
    report = runner.run_all(
        dataset.data,
        dataset.target,
        output_path=output_file,
    )

    assert set(report["comparison"]) == {
        "evolutionary_search",
        "random_search",
        "standard_baseline",
    }

    assert report["comparison"]["evolutionary_search"]["evaluations_used"] == 8
    assert report["comparison"]["random_search"]["evaluations_used"] == 8
    assert report["comparison"]["standard_baseline"]["evaluations_used"] == 3

    assert output_file.exists()

    with output_file.open(encoding="utf-8") as file:
        saved_report = json.load(file)

    assert saved_report["experiment"]["metric"] == "macro_f1"
