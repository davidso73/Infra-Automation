import json
import os
from typing import List, Literal
from pydantic import BaseModel, Field, ValidationError

# 1. Define the Data Model
class VMConfig(BaseModel):
    name: str = Field(..., min_length=3, max_length=20, pattern=r"^[a-z0-9-]+$")
    os_type: Literal["ubuntu-22.04", "debian-11", "rhel-9", "windows-2022"]
    cpu_cores: int = Field(..., gt=0, le=64)
    ram_gb: int = Field(..., gt=0, le=256)

    class Config:
        description = "Configuration schema for a Virtual Machine instance"

# 2. Storage Logic
CONFIG_PATH = "configs/instances.json"

def save_to_json(vm_data: VMConfig):
    """Stores the validated VM configuration into a JSON file."""
    # Ensure directory exists
    os.makedirs(os.path.dirname(CONFIG_PATH), exist_ok=True)
    
    # Load existing data or start fresh
    instances = []
    if os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "r") as f:
            try:
                instances = json.load(f)
            except json.JSONDecodeError:
                instances = []

    # Append new VM as a dict
    instances.append(vm_data.model_dump())

    with open(CONFIG_PATH, "w") as f:
        json.dump(instances, f, indent=4)
    print(f"\n Successfully saved {vm_data.name} to {CONFIG_PATH}")

# 3. User Prompt & Validation Logic
def prompt_user_for_vm():
    """Prompts the user for input and validates it against the VMConfig model."""
    print("--- Infrastructure Provisioning Tool ---")
    
    try:
        name = input("Enter VM Name (alphanumeric, e.g., 'web-server-01'): ")
        os_choice = input("Enter OS (ubuntu-22.04, debian-11, rhel-9, windows-2022): ")
        cpu = int(input("Enter CPU Cores (1-64): "))
        ram = int(input("Enter RAM in GB (1-256): "))

        # Validation happens here
        vm_instance = VMConfig(
            name=name,
            os_type=os_choice,
            cpu_cores=cpu,
            ram_gb=ram
        )
        
        save_to_json(vm_instance)

    except ValueError as e:
        if "invalid literal for int()" in str(e):
            print("\n Input Error: CPU and RAM must be numeric values.")
        else:
            print(f"\n Error: {e}")
    except ValidationError as e:
        print("\n Validation Failed:")
        for error in e.errors():
            field = error['loc'][0]
            message = error['msg']
            print(f"  - {field}: {message}")

if __name__ == "__main__":
    while True:
        prompt_user_for_vm()
        cont = input("\nProvision another machine? (y/n): ").lower()
        if cont != 'y':
            break