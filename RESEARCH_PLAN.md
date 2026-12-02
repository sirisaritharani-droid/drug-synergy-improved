# Drug Synergy Research - Improved Implementation

## Research Objective
Develop a machine learning framework for predicting
synergistic anti-cancer drug combinations using
drug resistance signatures, gene expression, and
drug chemical features.

## Proposed Improvements
1. Integrate drug resistance signatures (DRS).
2. Extract chemical fingerprints from drug structures.
3. Compare different feature combinations.
4. Evaluate generalization to unseen cancer cell lines.
5. Use SHAP for model explainability.

## Core Data Sources
1. DrugComb - Drug combination synergy data.
2. GDSC - Drug response and IC50 data.
3. LINCS - Gene expression data.
4. PubChem - Drug chemical structures.

## Planned Experiments
1. Gene expression only.
2. DRS only.
3. DRS + gene expression.
4. DRS + gene expression + chemical fingerprints.

## Planned Models
1. Random Forest
2. XGBoost
3. Support Vector Regression
4. Additional models after baseline evaluation.

## Evaluation
- MSE
- RMSE
- R-squared
- Pearson correlation
- Spearman correlation
- Unseen-cell-line evaluation

## Explainability
SHAP-based feature importance and interpretation.

## Important
All experiments must use real, documented datasets.
No synthetic results will be presented as biological findings.