from dataclasses import asdict, dataclass, field, asdict
from typing import Optional
import random


MODEL_FAMILIES = (
    "decision_tree",
    "random_forest",
    "gradient_boosting",
)

SEARCH_SPACE = {
    "decision_tree": {
        "criterion": ["gini", "entropy"],
        "max_depth": [None, 3, 5, 8, 12, 20],
        "min_samples_split": [2, 4, 6, 10, 15],
        "min_samples_leaf": [1, 2, 4, 6],
    },
    "random_forest": {
        "n_estimators": [50, 100, 150, 200],
        "max_depth": [None, 5, 10, 15, 20],
        "min_samples_split": [2, 4, 6, 10],
        "min_samples_leaf": [1, 2, 4],
        "max_features": ["sqrt", "log2", None],
    },
    "gradient_boosting": {
        "n_estimators": [50, 100, 150, 200],
        "learning_rate": [0.01, 0.05, 0.1, 0.2],
        "max_depth": [1, 2, 3, 4, 5],
        "subsample": [0.7, 0.85, 1.0],
        "min_samples_leaf": [1, 2, 4],
    },
}


@dataclass
class Candidate:
    model_family: str
    hyperparameters: dict
    feature_selection: str = "none"
    k_features: Optional[int] = None
    candidate_id: str = "unassigned"
    parent_ids: tuple = field(default_factory=tuple)
    generation: int = 0
    fitness: Optional[float] = None

    def __post_init__(self):
        if self.model_family not in MODEL_FAMILIES:
            raise ValueError(f"Unsupported model: {self.model_family}")

        if self.feature_selection not in ("none", "select_k_best"):
            raise ValueError("Unsupported feature-selection strategy")

        if self.feature_selection == "select_k_best":
            if self.k_features is None or self.k_features < 1:
                raise ValueError("k_features must be a positive integer")

        expected = set(SEARCH_SPACE[self.model_family])
        supplied = set(self.hyperparameters)

        if expected != supplied:
            raise ValueError(
                f"Invalid hyperparameters for {self.model_family}. "
                f"Expected {expected}, received {supplied}"
            )

    def to_dict(self):
        result = asdict(self)
        result["parent_ids"] = list(self.parent_ids)
        return result


def random_candidate(
    rng: random.Random,
    candidate_id: str = "unassigned",
    generation: int = 0,
    parent_ids: tuple = (),
    model_family: Optional[str] = None,
) -> Candidate:

    family = model_family or rng.choice(MODEL_FAMILIES)

    parameters = {
        name: rng.choice(values)
        for name, values in SEARCH_SPACE[family].items()
    }

    selection = rng.choice(["none", "select_k_best"])

    return Candidate(
        model_family=family,
        hyperparameters=parameters,
        feature_selection=selection,
        k_features=rng.choice([5, 10, 15, 20]) if selection == "select_k_best" else None,
        candidate_id=candidate_id,
        parent_ids=parent_ids,
        generation=generation,
    )
from dataclasses import asdict, dataclass, field, asdict
from typing import Optional
import random


MODEL_FAMILIES = (
    "decision_tree",
    "random_forest",
    "gradient_boosting",
)

SEARCH_SPACE = {
    "decision_tree": {
        "criterion": ["gini", "entropy"],
        "max_depth": [None, 3, 5, 8, 12, 20],
        "min_samples_split": [2, 4, 6, 10, 15],
        "min_samples_leaf": [1, 2, 4, 6],
    },
    "random_forest": {
        "n_estimators": [50, 100, 150, 200],
        "max_depth": [None, 5, 10, 15, 20],
        "min_samples_split": [2, 4, 6, 10],
        "min_samples_leaf": [1, 2, 4],
        "max_features": ["sqrt", "log2", None],
    },
    "gradient_boosting": {
        "n_estimators": [50, 100, 150, 200],
        "learning_rate": [0.01, 0.05, 0.1, 0.2],
        "max_depth": [1, 2, 3, 4, 5],
        "subsample": [0.7, 0.85, 1.0],
        "min_samples_leaf": [1, 2, 4],
    },
}


@dataclass
class Candidate:
    model_family: str
    hyperparameters: dict
    feature_selection: str = "none"
    k_features: Optional[int] = None
    candidate_id: str = "unassigned"
    parent_ids: tuple = field(default_factory=tuple)
    generation: int = 0
    fitness: Optional[float] = None

    def __post_init__(self):
        if self.model_family not in MODEL_FAMILIES:
            raise ValueError(f"Unsupported model: {self.model_family}")

        if self.feature_selection not in ("none", "select_k_best"):
            raise ValueError("Unsupported feature-selection strategy")

        if self.feature_selection == "select_k_best":
            if self.k_features is None or self.k_features < 1:
                raise ValueError("k_features must be a positive integer")

        expected = set(SEARCH_SPACE[self.model_family])
        supplied = set(self.hyperparameters)

        if expected != supplied:
            raise ValueError(
                f"Invalid hyperparameters for {self.model_family}. "
                f"Expected {expected}, received {supplied}"
            )

    def to_dict(self):
        result = asdict(self)
        result["parent_ids"] = list(self.parent_ids)
        return result


def random_candidate(
    rng: random.Random,
    candidate_id: str = "unassigned",
    generation: int = 0,
    parent_ids: tuple = (),
    model_family: Optional[str] = None,
) -> Candidate:

    family = model_family or rng.choice(MODEL_FAMILIES)

    parameters = {
        name: rng.choice(values)
        for name, values in SEARCH_SPACE[family].items()
    }

    selection = rng.choice(["none", "select_k_best"])

    return Candidate(
        model_family=family,
        hyperparameters=parameters,
        feature_selection=selection,
        k_features=rng.choice([5, 10, 15, 20]) if selection == "select_k_best" else None,
        candidate_id=candidate_id,
        parent_ids=parent_ids,
        generation=generation,
    )