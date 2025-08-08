import sys
from src.utils.exception import CustomException
from src.utils.logger import logging 
from src.entity.config_entity import ModellingConfig
from src.entity.artifact_entity import DataProcessorArtifact, ModellingArtifact
from src.model.classifier import ClassifierModel
from src.model.metric import get_scores
from src.utils.obj_handler import save_obj


class Modelling:
    """
    Handles training, evaluation, and saving of the classifier model.
    """

    def __init__(self, data_processor_artifact: DataProcessorArtifact, modelling_config: ModellingConfig):
        """
        Initializes the Modelling class with the provided data and configuration.

        :param data_processor_artifact: Processed data including train-test splits required for model training.
        :param modelling_config: Configuration object that includes model parameters and save path.
        :raises CustomException: If initialization fails due to an internal error.
        """
        try:
            logging.info("Starting the initialization of Modelling Module.")
            self.data_processor_artifact = data_processor_artifact
            self.modelling_config = modelling_config
            self.classifier = ClassifierModel()
            logging.info("Initialization is Done!")
        except Exception as e:
            logging.error("Error initializing Modelling class.")
            raise CustomException(e, sys)

    def train_and_evaluate(self) -> ModellingArtifact:
        """
        Trains the model using the training data, evaluates it on the test data, 
        and saves the trained model to the specified location.

        :returns ModellingArtifact: Object containing evaluation metrics and model path.
        :raises CustomException: If training, evaluation, or saving fails due to an internal error.
        """
        try:
            logging.info("Training the model...")
            self.classifier.train(self.data_processor_artifact.X_train, self.data_processor_artifact.y_train)
            logging.info("Model training completed.")

            logging.info("Saving the trained model...")
            save_obj(file_path=self.modelling_config.model_saved_file_path, obj=self.classifier.model)
            logging.info(f"Model saved at: {self.modelling_config.model_saved_file_path}")

            logging.info("Making predictions on test data...")
            y_pred = self.classifier.predict(self.data_processor_artifact.X_test)

            try:
                y_prob = self.classifier.predict_proba(self.data_processor_artifact.X_test)[:, 1]
            except Exception:
                y_prob = None

            logging.info("Evaluating the model...")
            scores = get_scores(
                y_true=self.data_processor_artifact.y_test,
                y_pred=y_pred,
            )

            logging.info(f"Model Evaluation Metrics: {scores}")

            return ModellingArtifact(
                accuracy=scores['accuracy'],
                f1_score=scores['f1_score'],
                precision_score=scores['precision'],
                recall_score=scores['recall'],
            )

        except Exception as e:
            logging.error("Error during training, saving or evaluation.")
            raise CustomException(e, sys)