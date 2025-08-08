from dataclasses import dataclass

@dataclass
class DataProcessorConfig:
    data_file_path: str
    values_to_drop: list
    columns_to_drop: list
    

@dataclass
class ModellingConfig:
    model_saved_file_path: str
