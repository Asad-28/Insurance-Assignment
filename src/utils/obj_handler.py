import joblib
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from typing import Any
from src.utils.logger import logging
from src.utils.exception import CustomException

def save_obj(obj: Any, file_path: str) -> None:
    """
    Saves a Python object to the specified file path.

    :param obj: Any serializable Python object
    :param file_path: Path where the object will be saved (e.g., "artifacts/object.pkl")
    """
    try:
        logging.info(f"Object saved is Started!")
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)

        joblib.dump(obj, file_path)
        logging.info(f"Object saved successfully at {file_path}")

    except Exception as e:
        logging.error("Failed to save object.")
        raise CustomException(e, sys)

def load_obj(file_path: str) -> Any:
    """
    Loads a Python object from the specified file path.

    :param file_path: Path to the saved object
    :return: The deserialized Python object
    """
    try:
        logging.info(f"Starting Object Loading!")
        obj = joblib.load(file_path)
        logging.info(f"Object loaded successfully from {file_path}")
        return obj

    except Exception as e:
        logging.error("Failed to load object!")
        raise CustomException(e, sys)