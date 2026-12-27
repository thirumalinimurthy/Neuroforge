from sklearn.datasets import load_breast_cancer

from neuroforge.core.experiment import ExperimentConfig
from neuroforge.baselines.standard import StandardBaseline


def test_standard_baseline():
    dataset = load_breast_cancer()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=8,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    result = StandardBaseline(config).run(
        dataset.data,
        dataset.target,
    )

    assert result.evaluations_used == 3
    assert len(result.evaluated_candidates) == 3
    assert result.best_candidate.fitness is not None

    for candidate in result.evaluated_candidates:
        assert 0 <= candidate.fitness <= 1
