import logging
import os
from datetime import datetime

# Generate a unique log file name with the current timestamp
LOG_FILE = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"

# Create the path for the log file within a "logs" directory in the current working directory
logs_path = os.path.join(os.getcwd(), "logs", LOG_FILE)

# Ensure the "logs" directory exists; if not, create it
os.makedirs(logs_path, exist_ok=True)

# Full path to the log file
LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

# Configure logging settings
logging.basicConfig(
    filename=LOG_FILE_PATH,  # Set the file to log output
    format="[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s",  # Log message format
    level=logging.INFO,  # Log messages of INFO level or higher
)