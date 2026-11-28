def train_xgboost(X_train, y_train, **params):
    """TODO: train an XGBoost classifier after defining the target and split."""
    from xgboost import XGBClassifier
    model = XGBClassifier(**params)
    model.fit(X_train, y_train)
    return model
