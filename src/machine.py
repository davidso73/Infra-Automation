from .logger_config import logger
import subprocess

class Machine:
    def __init__(self, name: str, os_type: str, cpu_cores: int, ram_gb: int):
        self.name = name
        self.os_type = os_type
        self.cpu_cores = cpu_cores
        self.ram_gb = ram_gb
        logger.info(f"Machine object '{self.name}' created.")

    def install_service(self, script_path: str):
        logger.info(f"PROVISIONING START: Installing services on {self.name}...")
        
        try:
            result = subprocess.run(
                ["sudo", "bash", script_path],
                check=True,
                capture_output=True,
                text=True
            )
            # Bash script already logs to the file, so we just log the Python-side success
            logger.info(f"PROVISIONING END: Successfully configured {self.name}.")
            return True

        except subprocess.CalledProcessError as e:
            logger.error(f"PROVISIONING ERROR on {self.name}: Script exited with code {e.returncode}")
            logger.error(f"Stderr: {e.stderr.strip()}")
            return False
        except Exception as e:
            logger.error(f"UNEXPECTED ERROR: {str(e)}")
            return False

    def to_dict(self):
        return self.__dict__