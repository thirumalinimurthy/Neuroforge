from sklearn.datasets import load_breast_cancer

from neuroforge.core.candidate import random_candidate
from neuroforge.core.experiment import ExperimentConfig
from neuroforge.evaluation.fitness import evaluate_candidate
from neuroforge.optimizers.evolutionary import EvolutionaryOptimizer

import random


def get_dataset():
    dataset = load_breast_cancer()
    return dataset.data, dataset.target


def test_candidate_generation():
    candidate = random_candidate(
        rng=random.Random(42),
        candidate_id="test-001",
    )

    assert candidate.model_family in {
        "decision_tree",
        "random_forest",
        "gradient_boosting",
    }

    assert candidate.candidate_id == "test-001"
    assert candidate.fitness is None


def test_fitness_evaluation():
    X, y = get_dataset()

    candidate = random_candidate(
        rng=random.Random(42),
        candidate_id="test-002",
    )

    result = evaluate_candidate(
        candidate,
        X,
        y,
        metric="macro_f1",
        cv_splits=3,
        seed=42,
    )

    assert 0 <= result.fitness <= 1
    assert len(result.fold_scores) == 3
    assert candidate.fitness == result.fitness
    assert result.duration_seconds >= 0


def test_evolutionary_optimizer_budget():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=4,
        evaluation_budget=12,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    optimizer = EvolutionaryOptimizer(config)
    result = optimizer.run(X, y)

    assert result.evaluations_used == 12
    assert result.best_candidate.fitness is not None
    assert len(result.history) >= 1
    assert result.best_candidate in result.evaluated_candidates


def test_evolutionary_lineage():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=8,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    result = EvolutionaryOptimizer(config).run(X, y)

    offspring = [
        candidate
        for candidate in result.evaluated_candidates
        if candidate.generation > 0
    ]

    assert len(offspring) > 0

    for candidate in offspring:
        assert len(candidate.parent_ids) == 2
        assert candidate.generation > 0
from sklearn.datasets import load_breast_cancer

from neuroforge.core.candidate import random_candidate
from neuroforge.core.experiment import ExperimentConfig
from neuroforge.evaluation.fitness import evaluate_candidate
from neuroforge.optimizers.evolutionary import EvolutionaryOptimizer

import random


def get_dataset():
    dataset = load_breast_cancer()
    return dataset.data, dataset.target


def test_candidate_generation():
    candidate = random_candidate(
        rng=random.Random(42),
        candidate_id="test-001",
    )

    assert candidate.model_family in {
        "decision_tree",
        "random_forest",
        "gradient_boosting",
    }

    assert candidate.candidate_id == "test-001"
    assert candidate.fitness is None


def test_fitness_evaluation():
    X, y = get_dataset()

    candidate = random_candidate(
        rng=random.Random(42),
        candidate_id="test-002",
    )

    result = evaluate_candidate(
        candidate,
        X,
        y,
        metric="macro_f1",
        cv_splits=3,
        seed=42,
    )

    assert 0 <= result.fitness <= 1
    assert len(result.fold_scores) == 3
    assert candidate.fitness == result.fitness
    assert result.duration_seconds >= 0


def test_evolutionary_optimizer_budget():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=4,
        evaluation_budget=12,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    optimizer = EvolutionaryOptimizer(config)
    result = optimizer.run(X, y)

    assert result.evaluations_used == 12
    assert result.best_candidate.fitness is not None
    assert len(result.history) >= 1
    assert result.best_candidate in result.evaluated_candidates


def test_evolutionary_lineage():
    X, y = get_dataset()

    config = ExperimentConfig(
        seed=42,
        population_size=4,
        generations=2,
        evaluation_budget=8,
        cv_splits=3,
        elite_count=2,
        tournament_size=2,
    )

    result = EvolutionaryOptimizer(config).run(X, y)

    offspring = [
        candidate
        for candidate in result.evaluated_candidates
        if candidate.generation > 0
    ]

    assert len(offspring) > 0

    for candidate in offspring:
        assert len(candidate.parent_ids) == 2
        assert candidate.generation > 0