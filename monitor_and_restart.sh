#!/bin/bash

# Path to your Python script
SCRIPT="api-loader-v2/main.py"

# Thresholds
LOW_CPU_THRESHOLD=0.3  # CPU usage percentage threshold
CHECK_INTERVAL=30       # Check every 30 seconds
LOW_CPU_DURATION=4      # Number of checks (2 minutes if CHECK_INTERVAL is 30 seconds)

# Function to start the script with automatic confirmation
start_script() {
    echo "Starting script with auto-confirm..."
    echo "b" | python "$SCRIPT" &
    SCRIPT_PID=$!
}

# Initial start of the script
start_script

# Monitor CPU usage and restart if needed
low_cpu_count=0

while true; do
    # Check if the Python process is still running
    if ! ps -p $SCRIPT_PID > /dev/null; then
        echo "Python script has stopped naturally. Exiting monitor."
        break
    fi

    # Check CPU usage of the process
    cpu_usage=$(top -b -n 1 -p $SCRIPT_PID | awk 'NR==8 {print $9}')


    # Trim whitespace from cpu_usage
    cpu_usage=$(echo "$cpu_usage" | xargs)

    # Check if CPU usage is below the threshold
    if (( $(echo "$cpu_usage <= $LOW_CPU_THRESHOLD" | bc -l) )); then
        ((low_cpu_count++))
    else
        low_cpu_count=0
    fi
    
    # If low CPU has persisted for the duration threshold, restart the script
    if (( low_cpu_count >= LOW_CPU_DURATION )); then
        echo "CPU usage is low for $((CHECK_INTERVAL * LOW_CPU_DURATION)) seconds, restarting the script..."
        kill $SCRIPT_PID
        start_script
        low_cpu_count=0
    fi

    # Wait before checking again
    sleep $CHECK_INTERVAL
done
