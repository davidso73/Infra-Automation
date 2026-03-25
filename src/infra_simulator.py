from src.logger_config import logger
from src.machine import Machine
from pydantic import BaseModel, Field, Literal, ValidationError
import json
import os

class VMInputSchema(BaseModel):
    name: str = Field(..., min_length=3)
    os_type: Literal["ubuntu-22.04", "debian-11"]
    cpu_cores: int = Field(..., gt=0)
    ram_gb: int = Field(..., gt=0)

class InfraManager:
    def collect_input(self):
        print("\n--- Infrastructure Portal ---")
        try:
            # Simulate input
            raw_data = {
                "name": input("Name: "),
                "os_type": input("OS: "),
                "cpu_cores": int(input("CPUs: ")),
                "ram_gb": int(input("RAM (GB): "))
            }

            # Validation
            validated = VMInputSchema(**raw_data)
            
            # Machine Creation & Service Install
            vm = Machine(**validated.model_dump())
            if vm.install_service("scripts/install_service.sh"):
                logger.info(f"System Check: {vm.name} is online.")
            else:
                logger.warning(f"System Check: {vm.name} is online but service failed.")

        except ValidationError as e:
            logger.error(f"VALIDATION FAILED: {e.json()}")
            print("Invalid input. Check logs for details.")
        except ValueError:
            logger.error("TYPE ERROR: User entered non-numeric value for CPU/RAM.")
            print("CPU and RAM must be numbers.")

if __name__ == "__main__":
    manager = InfraManager()
    manager.collect_input()