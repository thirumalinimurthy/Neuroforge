import json
import time
from pathlib import Path

import numpy as np

from neuroforge.core.experiment import ExperimentConfig
from neuroforge.optimizers.evolutionary import EvolutionaryOptimizer
from neuroforge.baselines.random_search import RandomSearch
from neuroforge.baselines.standard import StandardBaseline


class UnifiedExperimentRunner:

    def __init__(self, config: ExperimentConfig):
        self.config = config

    @staticmethod
    def _method_summary(result, duration):
        return {
            "best_candidate": result.best_candidate.to_dict(),
            "evaluations_used": result.evaluations_used,
            "duration_seconds": duration,
            "evaluated_candidates": [
                candidate.to_dict()
                for candidate in result.evaluated_candidates
            ],
        }

    def run_all(self, X, y, output_path=None):
        X = np.asarray(X)
        y = np.asarray(y)

        if X.ndim != 2 or y.ndim != 1 or len(X) != len(y):
            raise ValueError("Invalid dataset dimensions")

        if len(X) == 0:
            raise ValueError("Dataset cannot be empty")

        methods = {
            "evolutionary_search": EvolutionaryOptimizer(self.config),
            "random_search": RandomSearch(self.config),
            "standard_baseline": StandardBaseline(self.config),
        }

        results = {}
        total_start = time.perf_counter()

        for name, optimizer in methods.items():
            print(f"\nRunning {name}...")

            method_start = time.perf_counter()
            result = optimizer.run(X, y)
            method_duration = time.perf_counter() - method_start

            results[name] = self._method_summary(
                result,
                method_duration,
            )

        report = {
            "experiment": {
                "name": self.config.experiment_name,
                "seed": self.config.seed,
                "metric": self.config.metric,
                "cv_splits": self.config.cv_splits,
                "configured_evaluation_budget": self.config.evaluation_budget,
                "dataset_rows": int(X.shape[0]),
                "dataset_features": int(X.shape[1]),
            },
            "comparison": results,
            "total_duration_seconds": time.perf_counter() - total_start,
            "research_notes": [
                "All methods use the same dataset and CV configuration.",
                "Evolutionary and random search use the configured candidate budget.",
                "The standard baseline evaluates three predefined configurations.",
                "Candidate evaluations are not equivalent to total model fits.",
                "Duration is measured externally around each complete method run.",
            ],
        }

        if output_path is not None:
            destination = Path(output_path)
            destination.parent.mkdir(parents=True, exist_ok=True)

            with destination.open("w", encoding="utf-8") as file:
                json.dump(report, file, indent=2, allow_nan=False)

            print(f"\nReport saved to: {destination}")

        return report
