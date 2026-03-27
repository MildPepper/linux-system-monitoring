import time
import subprocess

with open('logs/system.log', 'r') as file:
	lines = file.readlines()


high_usage = False

for line in lines:
    
    if '%' in line or '/ ' in line:
        parts = line.split()

        for part in parts:
            if '%' in part:
                try:
                    value = float(part.replace('%', ''))

                    if value >= 80:
                        high_usage = True
                except:
                    pass
if high_usage:
    with open('logs/alert.log', 'a') as alert_file:
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        alert_file.write(f"[{timestamp}]) WARNING: High resource usage detected\n")
    print("Warning: High resource usage detected")
    subprocess.run(['notify-send', "Warning: High resource usage detected"])
else:
    print("All systems normal")
    subprocess.run(['notify-send', "All systems normal"])



