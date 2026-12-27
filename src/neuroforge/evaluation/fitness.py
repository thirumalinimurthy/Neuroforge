import time
from dataclasses import dataclass

import numpy as np

from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
)
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from neuroforge.core.candidate import Candidate


SCORING = {
    "macro_f1": "f1_macro",
    "accuracy": "accuracy",
    "balanced_accuracy": "balanced_accuracy",
}


@dataclass
class EvaluationResult:
    candidate_id: str
    fitness: float
    fold_scores: list
    mean_score: float
    std_score: float
    duration_seconds: float
    metric: str

    def to_dict(self):
        return {
            "candidate_id": self.candidate_id,
            "fitness": self.fitness,
            "fold_scores": self.fold_scores,
            "mean_score": self.mean_score,
            "std_score": self.std_score,
            "duration_seconds": self.duration_seconds,
            "metric": self.metric,
        }


def build_estimator(candidate: Candidate, seed: int):
    params = dict(candidate.hyperparameters)

    if candidate.model_family == "decision_tree":
        return DecisionTreeClassifier(
            **params,
            random_state=seed,
        )

    if candidate.model_family == "random_forest":
        return RandomForestClassifier(
            **params,
            random_state=seed,
            n_jobs=1,
        )

    if candidate.model_family == "gradient_boosting":
        return GradientBoostingClassifier(
            **params,
            random_state=seed,
        )

    raise ValueError("Unsupported model family")


def build_pipeline(candidate: Candidate, seed: int, n_features: int):
    steps = [
        ("imputer", SimpleImputer(strategy="median")),
    ]

    if candidate.feature_selection == "select_k_best":
        k = min(candidate.k_features, n_features)
        steps.append(
            ("feature_selection", SelectKBest(f_classif, k=k))
        )

    steps.append(
        ("model", build_estimator(candidate, seed))
    )

    return Pipeline(steps)


def evaluate_candidate(
    candidate: Candidate,
    X,
    y,
    metric: str = "macro_f1",
    cv_splits: int = 5,
    seed: int = 42,
) -> EvaluationResult:

    if metric not in SCORING:
        raise ValueError(f"Unsupported metric: {metric}")

    X = np.asarray(X, dtype=float)
    y = np.asarray(y)

    if X.ndim != 2:
        raise ValueError("X must be a two-dimensional feature matrix")

    if y.ndim != 1:
        raise ValueError("y must be a one-dimensional target array")

    if len(X) != len(y):
        raise ValueError("X and y must contain the same number of samples")

    if len(X) == 0 or X.shape[1] == 0:
        raise ValueError("Dataset must contain samples and features")

    if not np.isfinite(X).any():
        raise ValueError("Dataset contains no usable numeric values")

    if len(np.unique(y)) < 2:
        raise ValueError("Classification requires at least two classes")

    class_counts = np.unique(y, return_counts=True)[1]

    if class_counts.min() < cv_splits:
        raise ValueError(
            "Each class must have at least cv_splits samples"
        )

    pipeline = build_pipeline(candidate, seed, X.shape[1])

    splitter = StratifiedKFold(
        n_splits=cv_splits,
        shuffle=True,
        random_state=seed,
    )

    start = time.perf_counter()

    scores = cross_val_score(
        pipeline,
        X,
        y,
        cv=splitter,
        scoring=SCORING[metric],
        n_jobs=1,
        error_score="raise",
    )

    duration = time.perf_counter() - start

    mean_score = float(np.mean(scores))

    candidate.fitness = mean_score

    return EvaluationResult(
        candidate_id=candidate.candidate_id,
        fitness=mean_score,
        fold_scores=scores.tolist(),
        mean_score=mean_score,
        std_score=float(np.std(scores, ddof=1)),
        duration_seconds=duration,
        metric=metric,
    )
import time
from dataclasses import dataclass

import numpy as np

from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
)
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from neuroforge.core.candidate import Candidate


SCORING = {
    "macro_f1": "f1_macro",
    "accuracy": "accuracy",
    "balanced_accuracy": "balanced_accuracy",
}


@dataclass
class EvaluationResult:
    candidate_id: str
    fitness: float
    fold_scores: list
    mean_score: float
    std_score: float
    duration_seconds: float
    metric: str

    def to_dict(self):
        return {
            "candidate_id": self.candidate_id,
            "fitness": self.fitness,
            "fold_scores": self.fold_scores,
            "mean_score": self.mean_score,
            "std_score": self.std_score,
            "duration_seconds": self.duration_seconds,
            "metric": self.metric,
        }


def build_estimator(candidate: Candidate, seed: int):
    params = dict(candidate.hyperparameters)

    if candidate.model_family == "decision_tree":
        return DecisionTreeClassifier(
            **params,
            random_state=seed,
        )

    if candidate.model_family == "random_forest":
        return RandomForestClassifier(
            **params,
            random_state=seed,
            n_jobs=1,
        )

    if candidate.model_family == "gradient_boosting":
        return GradientBoostingClassifier(
            **params,
            random_state=seed,
        )

    raise ValueError("Unsupported model family")


def build_pipeline(candidate: Candidate, seed: int, n_features: int):
    steps = [
        ("imputer", SimpleImputer(strategy="median")),
    ]

    if candidate.feature_selection == "select_k_best":
        k = min(candidate.k_features, n_features)
        steps.append(
            ("feature_selection", SelectKBest(f_classif, k=k))
        )

    steps.append(
        ("model", build_estimator(candidate, seed))
    )

    return Pipeline(steps)


def evaluate_candidate(
    candidate: Candidate,
    X,
    y,
    metric: str = "macro_f1",
    cv_splits: int = 5,
    seed: int = 42,
) -> EvaluationResult:

    if metric not in SCORING:
        raise ValueError(f"Unsupported metric: {metric}")

    X = np.asarray(X, dtype=float)
    y = np.asarray(y)

    if X.ndim != 2:
        raise ValueError("X must be a two-dimensional feature matrix")

    if y.ndim != 1:
        raise ValueError("y must be a one-dimensional target array")

    if len(X) != len(y):
        raise ValueError("X and y must contain the same number of samples")

    if len(X) == 0 or X.shape[1] == 0:
        raise ValueError("Dataset must contain samples and features")

    if not np.isfinite(X).any():
        raise ValueError("Dataset contains no usable numeric values")

    if len(np.unique(y)) < 2:
        raise ValueError("Classification requires at least two classes")

    class_counts = np.unique(y, return_counts=True)[1]

    if class_counts.min() < cv_splits:
        raise ValueError(
            "Each class must have at least cv_splits samples"
        )

    pipeline = build_pipeline(candidate, seed, X.shape[1])

    splitter = StratifiedKFold(
        n_splits=cv_splits,
        shuffle=True,
        random_state=seed,
    )

    start = time.perf_counter()

    scores = cross_val_score(
        pipeline,
        X,
        y,
        cv=splitter,
        scoring=SCORING[metric],
        n_jobs=1,
        error_score="raise",
    )

    duration = time.perf_counter() - start

    mean_score = float(np.mean(scores))

    candidate.fitness = mean_score

    return EvaluationResult(
        candidate_id=candidate.candidate_id,
        fitness=mean_score,
        fold_scores=scores.tolist(),
        mean_score=mean_score,
        std_score=float(np.std(scores, ddof=1)),
        duration_seconds=duration,
        metric=metric,
    )