from dataclasses import dataclass, field
import random
import time

import numpy as np

from neuroforge.core.candidate import Candidate, random_candidate
from neuroforge.core.experiment import ExperimentConfig
from neuroforge.evaluation.fitness import EvaluationResult, evaluate_candidate


@dataclass
class RandomSearchResult:
    best_candidate: Candidate
    evaluated_candidates: list[Candidate] = field(default_factory=list)
    evaluation_results: list[EvaluationResult] = field(default_factory=list)
    history: list[dict] = field(default_factory=list)
    evaluations_used: int = 0
    duration_seconds: float = 0.0

    def to_dict(self):
        return {
            "best_candidate": self.best_candidate.to_dict(),
            "evaluations_used": self.evaluations_used,
            "duration_seconds": self.duration_seconds,
            "history": self.history,
            "evaluation_results": [
                result.to_dict() for result in self.evaluation_results
            ],
        }


class RandomSearch:
    def __init__(self, config: ExperimentConfig):
        self.config = config
        self.rng = random.Random(config.seed)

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
        history = []
        best_candidate = None
        best_score = float("-inf")

        for index in range(self.config.evaluation_budget):
            candidate = random_candidate(
                rng=self.rng,
                candidate_id=f"random-{index + 1:04d}",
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

            if result.fitness > best_score:
                best_score = result.fitness
                best_candidate = candidate

            history.append({
                "evaluation": index + 1,
                "candidate_id": candidate.candidate_id,
                "model_family": candidate.model_family,
                "fitness": result.fitness,
                "best_fitness_so_far": best_score,
            })

        return RandomSearchResult(
            best_candidate=best_candidate,
            evaluated_candidates=candidates,
            evaluation_results=results,
            history=history,
            evaluations_used=len(candidates),
            duration_seconds=time.perf_counter() - start,
        )
