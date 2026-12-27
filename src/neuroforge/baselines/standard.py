from dataclasses import dataclass, field
import time

import numpy as np

from neuroforge.core.candidate import Candidate
from neuroforge.core.experiment import ExperimentConfig
from neuroforge.evaluation.fitness import EvaluationResult, evaluate_candidate


STANDARD_CANDIDATES = [
    Candidate(
        model_family="decision_tree",
        hyperparameters={
            "criterion": "gini",
            "max_depth": None,
            "min_samples_split": 2,
            "min_samples_leaf": 1,
        },
        candidate_id="standard-decision-tree",
    ),
    Candidate(
        model_family="random_forest",
        hyperparameters={
            "n_estimators": 100,
            "max_depth": None,
            "min_samples_split": 2,
            "min_samples_leaf": 1,
            "max_features": "sqrt",
        },
        candidate_id="standard-random-forest",
    ),
    Candidate(
        model_family="gradient_boosting",
        hyperparameters={
            "n_estimators": 100,
            "learning_rate": 0.1,
            "max_depth": 3,
            "subsample": 1.0,
            "min_samples_leaf": 1,
        },
        candidate_id="standard-gradient-boosting",
    ),
]


@dataclass
class StandardResult:
    best_candidate: Candidate
    evaluated_candidates: list[Candidate] = field(default_factory=list)
    evaluation_results: list[EvaluationResult] = field(default_factory=list)
    evaluations_used: int = 0
    duration_seconds: float = 0.0

    def to_dict(self):
        return {
            "best_candidate": self.best_candidate.to_dict(),
            "evaluations_used": self.evaluations_used,
            "duration_seconds": self.duration_seconds,
            "evaluation_results": [
                result.to_dict() for result in self.evaluation_results
            ],
        }


class StandardBaseline:
    def __init__(self, config: ExperimentConfig):
        self.config = config

    def run(self, X, y):
        X = np.asarray(X)
        y = np.asarray(y)

        if X.ndim != 2 or y.ndim != 1 or len(X) != len(y):
            raise ValueError("Invalid dataset dimensions")
        if len(X) == 0:
            raise ValueError("Dataset cannot be empty")

        start = time.perf_counter()
        candidates = []
        results = []

        for template in STANDARD_CANDIDATES:
            candidate = Candidate(
                model_family=template.model_family,
                hyperparameters=template.hyperparameters.copy(),
                feature_selection=template.feature_selection,
                k_features=template.k_features,
                candidate_id=template.candidate_id,
            )

            result = evaluate_candidate(
                candidate,
                X,
                y,
                metric=self.config.metric,
                cv_splits=self.config.cv_splits,
                seed=self.config.seed,
            )

            candidates.append(candidate)
            results.append(result)

        best_candidate = max(candidates, key=lambda c: c.fitness)

        return StandardResult(
            best_candidate=best_candidate,
            evaluated_candidates=candidates,
            evaluation_results=results,
            evaluations_used=len(candidates),
            duration_seconds=time.perf_counter() - start,
        )
