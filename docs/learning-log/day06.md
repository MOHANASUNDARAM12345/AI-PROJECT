# Day 06 — Machine Learning

**Status: Completed** (both experiments exist, were run with real results, and the `.venv` dependency fix was applied and re-verified in Stage 2)

## Objective
Compare supervised vs unsupervised learning, classification vs clustering, on simple educational examples.

## Concepts learned
- **Supervised learning:** train on labelled data (Apple/Banana) → predict labels for new data. **Classification** is supervised prediction of a category.
- **Unsupervised learning:** find structure without labels. **Clustering** groups similar points.
- **KNN:** label by nearest neighbours. **Random Forest:** many decision trees voting. **Decision Tree:** if/else splits learned from data. **SVM:** finds the boundary with maximum margin.
- **K-Means:** pick centres, assign points to nearest centre, recompute centres, repeat. **Hierarchical clustering:** merge points step-by-step into a tree.
- **Accuracy:** % of correct predictions on test data. **Silhouette score:** how well-separated clusters are (higher = tighter, cleaner groups).

## Files (existing, reused — not modified in Stage 1)
- `ml_fruit_algorithms.py` — 1000 fruits (weight+size), train/test split, KNN / Random Forest / SVM / Decision Tree + K-Means / Hierarchical. (Named `ml_fruit_algorithms.py`; brief called it `ml_fruit.py`.)
- `ml_groups.py` — hand-written 2-centre K-Means on study hours `[1,2,2,3,9,10,11,12]`, no libraries needed.

## Test results (actually run, Stage 1 — not invented)
System Python (scikit-learn 1.10.0) ran `ml_fruit_algorithms.py`:
| Model | Accuracy |
|---|---|
| KNN | 100.00% |
| Random Forest | 100.00% |
| SVM | 100.00% |
| Decision Tree | 100.00% |
| K-Means silhouette | 76.39% |
| Hierarchical silhouette | 76.39% |

`ml_groups.py` converged to groups `[1,2,2,3]` / `[9,10,11,12]`, centres `2.0` / `10.5`.
Stage 1 note: in the project `.venv` the fruit script then **failed** (`ModuleNotFoundError: numpy`). **Fixed in Stage 2:** `numpy==2.5.5` + `scikit-learn==1.10.0` added to `requirements.txt`, installed into `.venv` with pip, and `ml_fruit_algorithms.py` re-run there — identical real results (100.00% accuracies, 76.39% silhouettes).

## What I learned
The fruit data is easy (two well-separated clouds), so 100% accuracy is believable here — and silhouette 76.39% says the clusters are clean but not perfectly round/separated.

## Remaining tasks
- [x] Stage 2 (approved): `numpy` + `scikit-learn` added to `requirements.txt`; fruit script verified in `.venv`.
- [x] Stage 4 (approved): identical copies placed in `experiments/machine_learning/` (hash-verified against the root originals, which were left in place); `ml_groups.py` copy re-run with the same centres 2.0 / 10.5.
