import random
from dataclasses import dataclass, field

from neuroforge.core.candidate import Candidate, random_candidate
from neuroforge.core.experiment import ExperimentConfig
from neuroforge.evaluation.fitness import (
    EvaluationResult,
    evaluate_candidate,
)


@dataclass
class EvolutionResult:
    best_candidate: Candidate
    history: list = field(default_factory=list)
    evaluated_candidates: list = field(default_factory=list)
    evaluation_results: list = field(default_factory=list)

    @property
    def evaluations_used(self):
        return len(self.evaluated_candidates)


class EvolutionaryOptimizer:

    def __init__(self, config: ExperimentConfig):
        self.config = config
        self.rng = random.Random(config.seed)
        self.next_id = 1

    def _new_id(self):
        candidate_id = f"candidate-{self.next_id:04d}"
        self.next_id += 1
        return candidate_id

    def _generate_candidate(self, generation=0, parents=()):
        return random_candidate(
            rng=self.rng,
            candidate_id=self._new_id(),
            generation=generation,
            parent_ids=tuple(parents),
        )

    def _evaluate(self, candidate, X, y, results):
        result = evaluate_candidate(
            candidate=candidate,
            X=X,
            y=y,
            metric=self.config.metric,
            cv_splits=self.config.cv_splits,
            seed=self.config.seed,
        )

        results.append(result)
        return result

    def _tournament_select(self, population):
        contestants = self.rng.sample(
            population,
            k=min(self.config.tournament_size, len(population)),
        )
        return max(contestants, key=lambda item: item.fitness)

    def _recombine(self, parent_a, parent_b, generation):
        family = self.rng.choice([
            parent_a.model_family,
            parent_b.model_family,
        ])

        base = (
            parent_a
            if parent_a.model_family == family
            else parent_b
        )

        other = parent_b if base is parent_a else parent_a
        parameters = dict(base.hyperparameters)

        if other.model_family == family:
            for key in parameters:
                if self.rng.random() < 0.5:
                    parameters[key] = other.hyperparameters[key]

        child = Candidate(
            model_family=family,
            hyperparameters=parameters,
            feature_selection=base.feature_selection,
            k_features=base.k_features,
            candidate_id=self._new_id(),
            parent_ids=(
                parent_a.candidate_id,
                parent_b.candidate_id,
            ),
            generation=generation,
        )

        if self.rng.random() < self.config.mutation_rate:
            child = self._mutate(child)

        return child

    def _mutate(self, candidate):
        parameters = dict(candidate.hyperparameters)

        random_version = random_candidate(
            rng=self.rng,
            model_family=candidate.model_family,
        )

        feature_selection = candidate.feature_selection
        k_features = candidate.k_features

        if self.rng.random() < 0.8:
            key = self.rng.choice(list(parameters))
            parameters[key] = random_version.hyperparameters[key]
        else:
            feature_selection = random_version.feature_selection
            k_features = random_version.k_features

        return Candidate(
            model_family=candidate.model_family,
            hyperparameters=parameters,
            feature_selection=feature_selection,
            k_features=k_features,
            candidate_id=candidate.candidate_id,
            parent_ids=candidate.parent_ids,
            generation=candidate.generation,
        )

    def _record_generation(self, generation, population, history, used):
        best = max(population, key=lambda item: item.fitness)

        history.append({
            "generation": generation,
            "evaluations_used": used,
            "best_fitness": float(best.fitness),
            "mean_fitness": float(
                sum(item.fitness for item in population) / len(population)
            ),
            "best_candidate_id": best.candidate_id,
        })

    def run(self, X, y):
        config = self.config

        maximum_budget = (
            config.population_size
            + config.generations
            * (config.population_size - config.elite_count)
        )

        if config.evaluation_budget > maximum_budget:
            raise ValueError(
                f"Evaluation budget is {config.evaluation_budget}, "
                f"but this configuration can evaluate at most "
                f"{maximum_budget} candidates. Increase generations "
                f"or population_size, or reduce the evaluation budget."
            )

        population = [
            self._generate_candidate(generation=0)
            for _ in range(config.population_size)
        ]

        evaluated = []
        results = []
        history = []

        # Evaluate the initial population.
        for candidate in population:
            self._evaluate(candidate, X, y, results)
            evaluated.append(candidate)

        self._record_generation(
            0, population, history, len(evaluated)
        )

        # Evolve the population.
        for generation in range(1, config.generations + 1):

            if len(evaluated) >= config.evaluation_budget:
                break

            ranked = sorted(
                population,
                key=lambda item: item.fitness,
                reverse=True,
            )

            next_population = ranked[:config.elite_count]

            remaining_budget = (
                config.evaluation_budget - len(evaluated)
            )

            offspring_limit = min(
                config.population_size - config.elite_count,
                remaining_budget,
            )

            offspring = []

            for _ in range(offspring_limit):
                parent_a = self._tournament_select(population)
                parent_b = self._tournament_select(population)

                child = self._recombine(
                    parent_a,
                    parent_b,
                    generation,
                )

                offspring.append(child)

            for candidate in offspring:
                self._evaluate(candidate, X, y, results)
                evaluated.append(candidate)
                next_population.append(candidate)

            population = next_population

            self._record_generation(
                generation,
                population,
                history,
                len(evaluated),
            )

        if len(evaluated) != config.evaluation_budget:
            raise RuntimeError(
                f"Expected {config.evaluation_budget} evaluations, "
                f"but completed {len(evaluated)}."
            )

        best = max(
            evaluated,
            key=lambda item: item.fitness,
        )

        return EvolutionResult(
            best_candidate=best,
            history=history,
            evaluated_candidates=evaluated,
            evaluation_results=results,
        )
