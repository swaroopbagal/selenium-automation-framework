from pathlib import Path
from datetime import datetime

def save_screenshot(driver, test_name):
    folder = Path("screenshots")
    folder.mkdir(exist_ok=True)
    safe_name = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in test_name)
    path = folder / f"{safe_name}_{datetime.now():%Y%m%d_%H%M%S}.png"
    driver.save_screenshot(str(path))
    return str(path)
