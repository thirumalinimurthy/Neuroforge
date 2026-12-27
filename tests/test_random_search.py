from sklearn.datasets import load_breast_cancer

from neuroforge.core.experiment import ExperimentConfig
from neuroforge.baselines.random_search import RandomSearch


def get_dataset():
    dataset = load_breast_cancer()
    return dataset.data, dataset.target


def test_random_search_budget():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=3,
        evaluation_budget=8,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    result = RandomSearch(config).run(X, y)

    assert result.evaluations_used == 8
    assert len(result.evaluated_candidates) == 8
    assert result.best_candidate.fitness is not None


def test_random_search_history():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=6,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    result = RandomSearch(config).run(X, y)

    assert len(result.history) == 6
    assert result.history[-1]["evaluation"] == 6


def test_random_search_reproducibility():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=5,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    first = RandomSearch(config).run(X, y)
    second = RandomSearch(config).run(X, y)

    first_scores = [item.fitness for item in first.evaluated_candidates]
    second_scores = [item.fitness for item in second.evaluated_candidates]

    assert first_scores == second_scores
