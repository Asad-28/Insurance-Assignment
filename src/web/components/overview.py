import numpy as np
import pandas as pd
import sys
from typing import Dict, List, Any
from src.utils.logger import logging
from src.utils.exception import CustomException


def generate_dataset_stats(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Generates statistical insights about the dataset including memory usage, missing data, 
    duplicate rows, and variable types.

    :param df: The input DataFrame.
    :type df: pd.DataFrame

    :return: A dictionary with dataset statistics.
    :rtype: Dict[str, Any]

    :raises CustomException: If an error occurs during processing.
    """
    try:
        logging.info("Generating dataset statistics...")

        memory_usage = df.memory_usage(deep=True)
        total_memory = memory_usage.sum()
        avg_row_memory = total_memory / len(df)

        missing_cells = df.isna().sum().sum()
        total_cells = df.shape[0] * df.shape[1]
        missing_percent = round((missing_cells / total_cells) * 100, 2)

        duplicate_rows = df.duplicated().sum()
        duplicate_percent = round((duplicate_rows / df.shape[0]) * 100, 2)

        types = df.dtypes
        num_vars = sum(types.apply(lambda t: np.issubdtype(t, np.number)))
        cat_vars = df.shape[1] - num_vars

        stats = {
            "num_variables": df.shape[1],
            "num_rows": df.shape[0],
            "missing_cells": missing_cells,
            "missing_percent": f"{missing_percent}%",
            "duplicate_rows": duplicate_rows,
            "duplicate_percent": f"{duplicate_percent}%",
            "total_memory": f"{round(total_memory / 1024, 1)} KB",
            "avg_row_memory": f"{round(avg_row_memory, 1)} B",
            "type_counts": {"Numerical": num_vars, "Categorical": cat_vars}
        }

        logging.info(f"Dataset stats generated: {stats}")
        return stats

    except Exception as e:
        logging.error("Failed to generate dataset statistics.")
        raise CustomException(e, sys)


def generate_column_insights(df: pd.DataFrame) -> List[Dict[str, str]]:
    """
    Generates column-level insights based on missing values, uniqueness, cardinality,
    skewness, and distribution patterns.

    :param df: The input DataFrame.
    :type df: pd.DataFrame

    :return: A list of dictionaries with descriptive tags for each column.
    :rtype: List[Dict[str, str]]

    :raises CustomException: If an error occurs during processing.
    """
    try:
        logging.info("Generating column-level insights...")
        insights = []

        for col in df.columns:
            col_data = df[col]
            desc = ""
            tag = ""

            if col_data.isna().sum() > 0:
                missing_pct = (col_data.isna().sum() / len(df)) * 100
                desc = f"{col} has {col_data.isna().sum()} ({round(missing_pct, 2)}%) missing values"
                tag = "Missing"
            elif col_data.nunique() == len(df):
                desc = f"{col} has all distinct values"
                tag = "Unique"
            elif col_data.nunique() > 100 and col_data.dtype == 'object':
                desc = f"{col} has a high cardinality: {col_data.nunique()} distinct values"
                tag = "High Cardinality"
            elif col_data.dtype in [np.float64, np.int64]:
                if abs(col_data.skew()) > 1:
                    desc = f"{col} is skewed"
                    tag = "Skewed"
                else:
                    desc = f"{col} is normally distributed"
                    tag = "Normal"
            elif col_data.nunique() == 1:
                desc = f"{col} has constant length 1"
                tag = "Constant Length"
            else:
                desc = f"{col} is uniformly distributed"
                tag = "Uniform"

            insights.append({"desc": desc, "tag": tag})

        logging.info("Column-level insights generated successfully.")
        return insights

    except Exception as e:
        logging.error("Failed to generate column-level insights.")
        raise CustomException(e, sys)