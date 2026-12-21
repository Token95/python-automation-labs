# python-automation-labs

Python automation coursework: system monitoring, HTTP checks, network device access, and database work with SQLite.

| File | What it does |
| --- | --- |
| `System_report.py` | Collects CPU, memory and disk usage and writes `system_report.csv` |
| `network.py` | Logs in to a Cisco device over SSH and runs `show ip interface brief` |
| `secure_database_lab/secure_database_automation.py` | Stores sample security events in SQLite with parameterized queries, flags errors, exports alerts to CSV |
| `test_psutil.py` | Prints current CPU, memory and disk usage |
| `test_request.py` | Checks that a website responds |
| `file_automation_test.py` | Creates a folder and writes a report file |
| `week1_python_basics.py` | First Python exercise |

## Setup

```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux and macOS
pip install -r requirements.txt
```

## Credentials

No logins are stored in this repo. `network.py` prompts for the device, username and password, or reads `LAB_HOST`, `LAB_USER` and `LAB_PASSWORD` from the environment. The device's SSH host key has to be in your `known_hosts` file first.
