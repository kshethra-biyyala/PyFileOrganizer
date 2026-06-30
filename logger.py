"""
1.Sets up logging for the whole project.
2.Every operation performed in file_manager.py and main.py is written in log file.
"""

import os
import logging

# Folder with log file
LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "operations.log")

# Create logs folder if not exists
os.makedirs(LOG_FOLDER, exist_ok=True)

# Configure the logging module:
# - level=INFO   -> log normal operations and errors (not debug-level noise)
# - filename     -> where logs are written
# - format       -> timestamp + log level + message
# - filemode="a" -> append to the file instead of overwriting it each run
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    filemode="a"
)


def write_log(message):
    """
    Records a successful operation in the log file.
    Example: write_log("Renamed notes.txt to File1.txt")
    """
    logging.info(message)


def write_error(message):
    """
    Records an error/exception in the log file.
    Example: write_error("Permission denied: report.pdf")
    """
    logging.error(message)
