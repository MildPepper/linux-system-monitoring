# 🖥️ Automated Linux System Monitoring & Alerting

A lightweight Linux-based system monitoring pipeline that collects system metrics, analyzes resource usage, and generates alerts using Bash and Python.

---

## 🚀 Features

- 📊 Collects system metrics (CPU, Memory, Disk)
- 📝 Structured logging of system data
- 🧠 Python-based log analysis for anomaly detection
- ⚠️ Alerts on high resource usage
- 🔔 Desktop notifications using `notify-send`
- ⏱️ Automated execution using cron scheduling



---

## ⚙️ How It Works

1. `monitor.sh` collects system metrics using Linux commands:
   - `top` (CPU)
   - `free` (Memory)
   - `df` (Disk)

2. Data is stored in `logs/system.log`

3. `analyzer.py`:
   - Parses logs
   - Detects high resource usage
   - Generates alerts

4. Alerts are:
   - Printed to terminal
   - Stored in `logs/alerts.log`
   - Sent as desktop notifications (optional)

---

## ▶️ How to Run

### Step 1: Make scripts executable
```bash
chmod +x monitor.sh run.sh
```
### Step 2: Run the pipeline
```bash
./run.sh
```

### Automate with Cron
```bash
crontab -e 
* * * * * /full/path/to/run.sh
```


