# Project plan

## Goal
Create an educational research prototype with two independent prediction paths and a shared explanation layer.

## Modules
1. Clinical data pipeline: load, validate, clean, transform de-identified tabular records.
2. Disease prediction: XGBoost classifier using selected clinical features.
3. Medical image analysis: TensorFlow CNN or transfer-learning classifier for one defined modality/task.
4. Visualization: Plotly EDA and model evaluation charts.
5. Retrieval: FAISS index over approved educational/reference material.
6. Explanation: constrained LLM summaries grounded in model outputs and retrieved passages.
7. Interface/testing: Gradio UI and Postman/API tests.
8. MLOps: W&B experiment tracking, GitHub versioning, Linux execution.

## Decisions to finalize
- Selected disease and prediction target
- Tabular dataset, provenance, license, labels, and feature dictionary
- Image modality, dataset, labels, and license
- LLM provider/model and approved reference corpus
- Intended users, exclusions, and evaluation thresholds

## 15-day schedule
| Day | Focus | Deliverable |
|---|---|---|
| 1 | Scope, Linux, repository | Project charter and repository |
| 2 | Dataset sourcing and governance | Data sheet and governance checklist |
| 3 | Polars data pipeline | Clean-data pipeline |
| 4 | EDA with Plotly | EDA notebook and charts |
| 5 | Feature engineering and safe splits | Feature pipeline |
| 6 | XGBoost baseline | Baseline model and report |
| 7 | XGBoost tuning and calibration | Selected tabular model |
| 8 | Image preprocessing and audit | Image pipeline |
| 9 | TensorFlow image model | Image model |
| 10 | W&B experiments | Tracked runs |
| 11 | FAISS knowledge index | Retrieval index |
| 12 | Guardrailed LLM | Explanation component and prompt tests |
| 13 | Gradio interface | Integrated prototype |
| 14 | Postman and integration tests | Test collection and report |
| 15 | Final validation and presentation | README, model cards, demo and report |
