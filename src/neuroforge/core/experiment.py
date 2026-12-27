from dataclasses import dataclass


@dataclass
class ExperimentConfig:
    experiment_name: str = "neuroforge-experiment"
    seed: int = 42

    population_size: int = 8
    generations: int = 5
    evaluation_budget: int = 40

    cv_splits: int = 5
    metric: str = "macro_f1"

    mutation_rate: float = 0.30
    elite_count: int = 2
    tournament_size: int = 3

    def __post_init__(self):
        if self.population_size < 2:
            raise ValueError("Population size must be at least 2")

        if self.generations < 1:
            raise ValueError("At least one generation is required")

        if self.evaluation_budget < self.population_size:
            raise ValueError(
                "Evaluation budget must cover the initial population"
            )

        if self.cv_splits < 2:
            raise ValueError("At least 2 CV splits are required")

        if self.metric not in {
            "macro_f1",
            "accuracy",
            "balanced_accuracy",
        }:
            raise ValueError("Unsupported optimization metric")

        if not 0 <= self.mutation_rate <= 1:
            raise ValueError("Mutation rate must be between 0 and 1")

        if not 1 <= self.elite_count < self.population_size:
            raise ValueError("Invalid elite count")

        if self.tournament_size < 2:
            raise ValueError("Tournament size must be at least 2")
        from dataclasses import dataclass


@dataclass
class ExperimentConfig:
    experiment_name: str = "neuroforge-experiment"
    seed: int = 42

    population_size: int = 8
    generations: int = 5
    evaluation_budget: int = 40

    cv_splits: int = 5
    metric: str = "macro_f1"

    mutation_rate: float = 0.30
    elite_count: int = 2
    tournament_size: int = 3

    def __post_init__(self):
        if self.population_size < 2:
            raise ValueError("Population size must be at least 2")

        if self.generations < 1:
            raise ValueError("At least one generation is required")

        if self.evaluation_budget < self.population_size:
            raise ValueError(
                "Evaluation budget must cover the initial population"
            )

        if self.cv_splits < 2:
            raise ValueError("At least 2 CV splits are required")

        if self.metric not in {
            "macro_f1",
            "accuracy",
            "balanced_accuracy",
        }:
            raise ValueError("Unsupported optimization metric")

        if not 0 <= self.mutation_rate <= 1:
            raise ValueError("Mutation rate must be between 0 and 1")

        if not 1 <= self.elite_count < self.population_size:
            raise ValueError("Invalid elite count")

        if self.tournament_size < 2:
            raise ValueError("Tournament size must be at least 2")