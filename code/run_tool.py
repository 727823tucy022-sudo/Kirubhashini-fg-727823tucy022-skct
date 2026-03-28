import subprocess
from datetime import datetime

print("Running Shodan Tool...")
subprocess.run(["python3", "tool_main.py"])
print("Timestamp:", datetime.now())
