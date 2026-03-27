#!/usr/bin/env bash

log_file="logs/system.log"
mkdir -p logs


echo "==== SYSTEM REPORT ====" >> "$log_file"

echo "DATE: $(date)" >> "$log_file"

echo "CPU:" >> "$log_file"

top -b -n 1 | grep "%Cpu(s)" >> "$log_file"

echo "MEMORY:" >> "$log_file"

free -h >> "$log_file"

echo "DISK:" >> "$log_file"

df -h / >> "$log_file"

echo "----------------------" >> "$log_file"

echo "" >> "$log_file"

echo "Report generated successfully in $log_file"



