# Example: launch_chrome.py

Simple script that uses `selenium` + `webdriver-manager` to launch Chrome and open https://www.example.com.

Usage (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
python examples/launch_chrome.py
```

Notes:
- Ensure Google Chrome is installed on the system.
- To run without a visible window, enable the `--headless=new` option in the script.
