import os
import sys
import numpy as np
import pandas as pd
from typing import Union, Dict, Any
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from src.constants.model_constants import MODEL_SAVED_FILE_PATH
from src.utils.logger import logging
from src.utils.exception import CustomException
from src.utils.obj_handler import load_obj
import warnings

def make_prediction(
    input_data: Union[np.ndarray, pd.DataFrame, list]
) -> Dict[str, Any]:
    """
    Makes a prediction using the pre-loaded model.

    :param input_data: Input features for prediction. Can be a list, numpy array, or pandas DataFrame.
    :type input_data: Union[np.ndarray, pd.DataFrame, list]

    :returns: Dictionary containing prediction results.
    :rtype: Dict[str, Any]

    :raises CustomException: If prediction fails due to an internal error.
    """
    try:
        logging.info("Preparing input data for prediction...")

        if isinstance(input_data, list):
            input_data = np.array(input_data)

        if isinstance(input_data, np.ndarray) and input_data.ndim == 1:
            input_data = input_data.reshape(1, -1)

        model = load_obj(MODEL_SAVED_FILE_PATH)
        logging.info("Performing prediction...")

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", category=UserWarning)
            predictions = model.predict(input_data)

        result  = predictions[0] if hasattr(predictions, '__getitem__') else predictions
      
        logging.info(f"Prediction results: {result}")
        return result

    except Exception as e:
        logging.error("Prediction failed!")
        raise CustomException(e, sys)


if __name__ == "__main__":
    sample_input = [45, 0, 0, 57, 0, 0]
    prediction = make_prediction(sample_input)
    print("Prediction:",prediction)