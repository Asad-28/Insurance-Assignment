import os
import sys
from typing import NoReturn
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.components.data_processor import DataProcessor
from src.components.modelling import Modelling
from src.entity.config_entity import DataProcessorConfig, ModellingConfig
from src.constants.components_constants import (
    DATA_FILE_PATH,
    VALUES_TO_DROP,
    COLUMNS_TO_DROP, 
)
from src.constants.model_constants import MODEL_SAVED_FILE_PATH
from src.model import CustomException, logging


def start_training_pipeline()-> NoReturn:
    """
    Starts the end-to-end training pipeline for data processing and model training.

    This function performs the following:
    1. Initializes configuration objects for data processing and modelling.
    2. Processes the raw data using the DataProcessor.
    3. Trains the model and evaluates its performance using the Modelling class.
    4. Logs all steps and evaluation metrics.

    :raises CustomException: If any error occurs during the pipeline execution.
    """
    try:
        logging.info("Starting training pipeline...")

        logging.info("Entered in Data Processor")
        data_processor_config = DataProcessorConfig(
            data_file_path = DATA_FILE_PATH,
            values_to_drop = VALUES_TO_DROP,
            columns_to_drop = COLUMNS_TO_DROP
        )
        logging.info("Exited from Data Processor")
        logging.info("Entered in Modelling")
        modelling_config = ModellingConfig(
            model_saved_file_path = MODEL_SAVED_FILE_PATH
        )

        processor = DataProcessor(data_processor_config = data_processor_config)
        data_artifact = processor.initiate_data_processing()
        modelling = Modelling(
            data_processor_artifact=data_artifact, 
            modelling_config=modelling_config       
        )
        modelling_artifact = modelling.train_and_evaluate()
        
        logging.info("Model training complete.")
        logging.info("Exited from Modelling")
        logging.info(f"Evaluation metrics:\n{modelling_artifact}")

    except Exception as e:
        logging.error("Error in training pipeline.")
        raise CustomException(e, sys)


if __name__ == "__main__":
    start_training_pipeline()