from sklearn.metrics import (
    accuracy_score, confusion_matrix, f1_score, precision_score,
    recall_score, roc_auc_score
)

def evaluate_classifier(model, X_test, y_test):
    predictions = model.predict(X_test)
    results = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions, zero_division=0),
        "recall_sensitivity": recall_score(y_test, predictions, zero_division=0),
        "f1": f1_score(y_test, predictions, zero_division=0),
        "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
    }
    if hasattr(model, "predict_proba"):
        try:
            results["roc_auc"] = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])
        except ValueError:
            results["roc_auc"] = None
    return results
