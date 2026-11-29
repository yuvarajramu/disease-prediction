def explain_prediction(model_output: dict, retrieved_passages: list[str]) -> str:
    """TODO: call the chosen LLM provider with constrained, non-diagnostic instructions.

    Keep the LLM outside the prediction path. Never send identifiable patient data.
    """
    raise NotImplementedError
