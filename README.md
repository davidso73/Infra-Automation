# Infrastructure Provisioning Simulator

A modular Python and Bash-based tool designed to simulate the dynamic definition, validation, and provisioning of virtual infrastructure. This project demonstrates object-oriented design, automated service installation, and robust error handling.

##  Objectives
* **Dynamic Configuration:** Allow users to define VM specs (CPU, RAM, OS) via CLI.
* **Strict Validation:** Use `Pydantic` to ensure infrastructure follows naming and hardware constraints.
* **Hybrid Automation:** Bridge Python logic with Bash scripts to configure OS services (Nginx).
* **Auditability:** Maintain a unified log file tracking both Python events and Bash execution.

##  Setup & Execution

### Prerequisites
* Python 3.10+
* Linux environment (for Bash script execution)
* Sudo privileges (required for Nginx installation)

### Installation
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/yourusername/infra-provisioner.git](https://github.com/yourusername/infra-provisioner.git)
    cd infra-provisioner
    ```

2.  **Install dependencies:**
    ```bash
    pip install pydantic
    ```

3.  **Set permissions:**
    ```bash
    chmod +x scripts/install_service.sh
    ```

### Running the Tool
Execute the main simulator:
```bash
python3 infra_simulator.py