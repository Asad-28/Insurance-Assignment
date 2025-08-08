import sys
from sklearn.ensemble import GradientBoostingClassifier
from src.utils.exception import CustomException
from src.utils.logger import logging
from src.configuration.model_config import gradient_boost_config


class ClassifierModel:
    """
    A wrapper class for the GradientBoostingClassifier model using external config.
    """

    def __init__(self):
        """
        Initializes the GradientBoostingClassifier with parameters from configuration.
        """
        try:
            logging.info("Initializing ClassifierModel with GradientBoostingClassifier.")
            self.model = GradientBoostingClassifier(**gradient_boost_config)
            logging.info(f"GradientBoostingClassifier initialized with config: {gradient_boost_config}")
        except Exception as e:
            logging.error("Failed to initialize ClassifierModel.")
            raise CustomException(e, sys)

    def train(self, X_train, y_train):
        """
        Trains the classifier model.

        Args:
            X_train: Training features
            y_train: Training labels
        """
        try:
            logging.info("Training ClassifierModel.")
            self.model.fit(X_train, y_train)
            logging.info("Training completed.")
        except Exception as e:
            logging.error("Error during training ClassifierModel.")
            raise CustomException(e, sys)

    def predict(self, X):
        """
        Makes predictions using the trained model.

        Args:
            X: Input features

        Returns:
            Predicted labels
        """
        try:
            logging.info("Making predictions using ClassifierModel.")
            return self.model.predict(X)
        except Exception as e:
            logging.error("Error during prediction in ClassifierModel.")
            raise CustomException(e, sys)

    def predict_proba(self, X):
        """
        Returns class probabilities using the trained model.

        Args:
            X: Input features

        Returns:
            Probabilities for each class
        """
        try:
            logging.info("Predicting probabilities using ClassifierModel.")
            return self.model.predict_proba(X)
        except Exception as e:
            logging.error("Error during probability prediction in ClassifierModel.")
            raise CustomException(e, sys)