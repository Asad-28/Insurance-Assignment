from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from src.utils.csv_handler import read_data 
from src.utils.exception import CustomException
from src.utils.logger import logging 
from src.entity.config_entity import DataProcessorConfig
from src.entity.artifact_entity import DataProcessorArtifact
from src.configuration.components_config import train_test_config


class DataProcessor:
    """
    Handles preprocessing of insurance data for model training.
    """

    def __init__(self, data_processor_config: DataProcessorConfig):
        """
        Initializes the DataProcessor with the provided configuration.

        :param data_processor_config: Configuration object that contains parameters 
                                    such as the path to the data file and any 
                                    preprocessing settings.
        :raises CustomException: If initialization fails due to an internal error.
        """
        try:
            logging.info("Started the Initialization of Data Processor.")
            self.data_processor_config = data_processor_config
            logging.info(f"DataProcessor initialized with file path: {self.data_processor_config.data_file_path}")
        except Exception as e:
            logging.error("Error initializing DataProcessor class.")
            raise CustomException(e)

    def initiate_data_processing(self) -> DataProcessorArtifact:
        """
        Processes the dataset by loading it from the configured file path, 
        performing preprocessing, and splitting it into training and testing sets.

        :return: DataProcessorArtifact object containing the processed 
                X_train, X_test, y_train, and y_test data splits.
        :raises CustomException: If data processing or splitting fails.
        """
        try:
            logging.info("Starting data processing.")
            df = read_data(self.data_processor_config.data_file_path)
            filtered_data = df[~df['PremiumPrice'].isin(self.data_processor_config.values_to_drop)]
            filtered_data = filtered_data.drop(columns=self.data_processor_config.columns_to_drop, errors='ignore')
            X = filtered_data.drop('PremiumPrice', axis=1)
            y = filtered_data['PremiumPrice']
            
            if y.dtype == 'object':
                y = LabelEncoder().fit_transform(y)
                logging.info("Target variable encoded using LabelEncoder.")

            X_train, X_test, y_train, y_test = train_test_split(
                X, y,
                stratify=y,
                test_size=train_test_config['test_size'],
                random_state=train_test_config['random_state']
            )
            logging.info("Data processing completed successfully.")
            
            return DataProcessorArtifact(
                X_train=X_train,
                X_test=X_test,
                y_train=y_train,
                y_test=y_test
            )

        except Exception as e:
            logging.error("Exception occurred during data processing.")
            raise CustomException(e)