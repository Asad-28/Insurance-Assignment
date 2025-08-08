import os
import sys
import pandas as pd
from typing import Optional

from src.utils.logger import logging
from src.utils.exception import CustomException


def read_data(file_path: str) -> pd.DataFrame:
    """
    Reads a CSV file and returns a pandas DataFrame.

    :param file_path: Path to the CSV file
    :return: pandas DataFrame
    """
    try:
        logging.info(f"Reading data from {file_path}")
        if not file_path.endswith(".csv"):
            logging.warning(f"The file {file_path} does not have a .csv extension.")

        df = pd.read_csv(file_path)
        if df.empty:
            logging.warning(f"The file {file_path} is empty.")

        logging.info(f"Successfully read {len(df)} rows and {len(df.columns)} columns from {file_path}")
        return df

    except Exception as e:
        logging.error("Failed to read CSV file.")
        raise CustomException(e, sys)


def save_csv_to_file(df: pd.DataFrame, file_path: str) -> None:
    """
    Saves a pandas DataFrame to a CSV file at the specified path.

    :param df: pandas DataFrame to be saved
    :param file_path: Path where the CSV file will be saved
    """
    try:
        if df.empty:
            logging.warning("Attempting to save an empty DataFrame.")

        if not file_path.endswith(".csv"):
            logging.warning(f"The file path {file_path} does not end with .csv")

        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)

        df.to_csv(file_path, index=False)
        logging.info(f"CSV file saved successfully at {file_path}")

    except Exception as e:
        logging.error("Failed to save CSV file.")
        raise CustomException(e, sys)