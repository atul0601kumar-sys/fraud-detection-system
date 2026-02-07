from sklearn.metrics import precision_score, recall_score

def evaluate(y_true, y_pred):
    """
    Calculate fraud detection performance.
    """

    precision = precision_score(y_true, y_pred)
    recall = recall_score(y_true, y_pred)

    return {
        "precision": precision,
        "recall": recall
    }
