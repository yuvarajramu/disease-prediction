# AI-Based Disease Prediction and Medical Image Analysis

An educational research prototype combining:
- Structured clinical-data disease-risk classification with XGBoost
- Medical-image classification with TensorFlow/Keras
- Approved-reference retrieval with FAISS
- Guardrailed LLM explanations
- Gradio interface and Plotly visualizations
- Experiment tracking with Weights & Biases

> **Safety notice:** This project is for education and research demonstration only. It is not a medical device and must not be used for diagnosis, treatment, or clinical decision-making. Use only de-identified, licensed, synthetic, or institutionally approved data.

## Project structure

```text
disease-prediction/
├── app/                  # Gradio application
├── configs/              # Model and application configuration
├── data/                 # Local datasets (never commit private patient data)
│   ├── raw/
│   ├── processed/
│   └── external/
├── docs/                 # Data sheet, model cards, governance and reports
├── models/               # Locally saved model artifacts (not committed)
├── notebooks/            # Exploration and experiments
├── postman/              # API test collection
├── reports/              # Evaluation charts and experiment reports
├── src/
│   ├── data/             # Data loading and validation
│   ├── features/         # Preprocessing and feature engineering
│   ├── models/           # XGBoost and TensorFlow training/inference
│   ├── retrieval/        # Embeddings and FAISS search
│   └── explanation/      # Guardrailed LLM explanation
├── tests/                # Unit and integration tests
├── requirements.txt
└── .env.example
```

## Planned workflows

1. Clinical data → validation/preprocessing → XGBoost → risk estimate and evaluation.
2. Medical image → validation/preprocessing → TensorFlow CNN/transfer learning → research classification.
3. Model output + retrieved approved reference passages → constrained LLM explanation.
4. Gradio presents results, Plotly charts, model information, limitations, and warnings.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

Configure secrets locally in `.env`. Never commit `.env`, API keys, patient data, or private model artifacts.

## Development order

1. Define one tabular disease task and one image classification task.
2. Select and document suitable datasets, labels, licenses, and intended use.
3. Build data validation and exploratory analysis.
4. Train and evaluate the XGBoost baseline.
5. Build and evaluate the TensorFlow image classifier.
6. Add experiment tracking, retrieval, and guarded explanations.
7. Integrate the Gradio interface and tests.

See `docs/PROJECT_PLAN.md` for the implementation plan.

## Responsible use checklist

- [ ] Dataset license/permission and provenance documented
- [ ] Data de-identified; no patient identifiers in repository, logs, W&B, or LLM requests
- [ ] Patient-level splits used where applicable
- [ ] Test set kept untouched until final evaluation
- [ ] False negatives and subgroup performance reviewed
- [ ] Probabilities calibrated before being described as risk estimates
- [ ] LLM is outside the prediction path and cannot alter model scores
- [ ] UI clearly states research-only limitations
