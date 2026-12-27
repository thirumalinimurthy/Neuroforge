# NeuroForge Research Design

## 1. Research question

Can evolutionary optimization discover competitive machine-learning
configurations more efficiently than random search and standard
configurations under an equivalent computational budget?

## 2. Initial scope

The first version studies classical supervised classification.

Candidate model families:
- Decision Tree
- Random Forest
- Gradient Boosting

Search dimensions:
- Model hyperparameters
- Feature-selection strategies
- Model-family selection

## 3. Experimental arms

A. Evolutionary Search
B. Random Search
C. Standard Model Configurations

All arms use the same dataset, outer train/test split, preprocessing
rules, validation procedure and candidate-evaluation budget.

## 4. Data protocol

1. Create a reproducible stratified train/test split.
2. Keep the test set untouched during optimization.
3. Perform model selection using cross-validation on training data.
4. Place preprocessing and feature selection inside the fitted
   cross-validation pipeline.
5. Evaluate selected configurations on the test set only after
   the search procedure is complete.

No test-set information may influence candidate selection.

## 5. Fitness

The initial primary objective is validation macro-F1.

Secondary metrics:
- Accuracy
- Balanced accuracy
- Precision
- Recall
- Evaluation duration

The optimization objective must be declared before an experiment starts.

## 6. Fair comparison

The primary comparison uses an equal number of candidate evaluations
and identical cross-validation conditions.

We will additionally record:
- Total model fits
- Wall-clock duration
- Number of generations
- Candidate evaluation failures

Equal candidate counts do not necessarily mean equal compute time.
Both will be reported.

## 7. Reproducibility

Every experiment records:
- Dataset identifier and fingerprint
- Random seed
- Search-space definition
- Model configurations
- Evaluation metric
- Cross-validation settings
- Software versions
- Candidate evaluation history
- Runtime measurements

Multiple independent seeds will be used where feasible.

## 8. Statistical analysis

Report per-seed outcomes, means, standard deviations and uncertainty
intervals. Use paired comparisons when experimental runs are genuinely
matched. Do not claim superiority based on a single run.

## 9. Ablation studies

Planned comparisons:
- Mutation-only versus mutation plus recombination
- Different selection strategies
- Feature selection enabled versus disabled
- Different population sizes

## 10. Limitations

Results on a small collection of benchmark datasets do not establish
general superiority across all machine-learning problems.

Search performance depends on the chosen search space, budget,
dataset, evaluation metric and implementation.

No performance improvement will be claimed before experiments
provide evidence.
