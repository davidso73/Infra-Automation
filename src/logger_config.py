import logging
import os

def setup_logging():
    os.makedirs("logs", exist_ok=True)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - [PYTHON-%(levelname)s] - %(message)s',
        handlers=[
            logging.FileHandler("logs/provisioning.log"),
            logging.StreamHandler() # Also print to console
        ]
    )
    return logging.getLogger("InfraLogger")

logger = setup_logging()