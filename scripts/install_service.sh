#!/bin/bash

# Configuration
LOG_FILE="logs/provisioning.log"
SERVICE="nginx"

# Ensure log directory exists
mkdir -p logs

log_message() {
    local LEVEL=$1
    local MESSAGE=$2
    echo "$(date '+%Y-%m-%d %H:%M:%S') - [BASH-$LEVEL] - $MESSAGE" | tee -a "$LOG_FILE"
}

log_message "INFO" "Starting service configuration for: $SERVICE"

# 1. Root Check
if [[ $EUID -ne 0 ]]; then
   log_message "ERROR" "Installation failed: Script must be run as root/sudo"
   exit 1
fi

# 2. Check and Install
if dpkg -l | grep -q "$SERVICE"; then
    log_message "INFO" "$SERVICE is already installed. Skipping."
else
    log_message "INFO" "Attempting to install $SERVICE..."
    if apt-get update -y && apt-get install -y "$SERVICE" > /dev/null 2>&1; then
        log_message "SUCCESS" "$SERVICE installed successfully."
    else
        log_message "ERROR" "Apt failed to install $SERVICE."
        exit 1
    fi
fi

log_message "INFO" "Configuration complete for $SERVICE."
exit 0