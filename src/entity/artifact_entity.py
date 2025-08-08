from dataclasses import dataclass
import pandas as pd
from typing import Optional

@dataclass
class DataProcessorArtifact:
    X_train: pd.DataFrame
    X_test: pd.DataFrame
    y_train: pd.Series
    y_test: pd.Series

@dataclass
class ModellingArtifact:
    accuracy: float
    f1_score: float
    precision_score: float
    recall_score: float
    