from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import numpy as np
from typing import Optional, Dict
from src.utils.exception import CustomException
from src.utils.logger import logging
import sys

def get_scores(y_true: np.ndarray, y_pred: np.ndarray, y_prob: Optional[np.ndarray] = None) -> Dict[str, float]:
    """
    Computes classification evaluation metrics including accuracy, precision, recall, and F1 score.
    Optionally computes log loss if predicted probabilities are provided.

    Args:
        y_true (np.ndarray): True class labels.
        y_pred (np.ndarray): Predicted class labels.
        y_prob (Optional[np.ndarray], optional): Predicted class probabilities. Defaults to None.

    Returns:
        Dict[str, float]: Dictionary containing evaluation metrics.
            - 'accuracy': Accuracy score
            - 'precision': Precision score (macro average)
            - 'recall': Recall score (macro average)
            - 'f1_score': F1 score (macro average)
            - 'log_loss' (optional): Logarithmic loss, if `y_prob` is provided
    """
    try:
        logging.info("Calculating classification metrics...")
        
        scores = {
            "accuracy": accuracy_score(y_true, y_pred),
            "precision": precision_score(y_true, y_pred, average="macro"),
            "recall": recall_score(y_true, y_pred, average="macro"),
            "f1_score": f1_score(y_true, y_pred, average="macro")
        }

        logging.info(f"Evaluation metrics: {scores}")
        return scores

    except Exception as e:
        logging.error("Error occurred while calculating metrics.")
        raise CustomException(e, sys)