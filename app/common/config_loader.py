import os, sys
from pathlib import Path
from dotenv import load_dotenv

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")

def get_env_path(key):
    value = os.getenv(key)
    if not value:
        raise RuntimeError(f"Missing environment variable: {key}")
    return BASE_DIR / value

CHROME_PATH = get_env_path("CHROME_PATH")
DRIVER_PATH = get_env_path("CHROMEDRIVER_PATH")
USER_DATA   = get_env_path("USER_DATA_DIR")

abnormal_url = os.getenv("ABNORMAL_URL")
ABNORMAL_URL_LIST = abnormal_url.split("_;_") if abnormal_url else []

user_list = os.getenv("USER_LIST")
USER_LIST = user_list.split("_;_") if user_list else []

#SAMPLE_CONST = os.getenv("SAMPLE_CONST")

#sample_const_list = os.getenv("ABNORMAL_XPATH")
#SAMPLE_CONST_LIST= sample_const_list.split("_;_") if sample_const_list else []