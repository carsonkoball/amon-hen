from datetime import date
from pathlib import Path

from amon_hen.common.filesystem import get_script_data_dir, get_script_log_dir

SCRIPT_NAME = __package__.split(".")[-1]

# Storage
DATA_DIR = get_script_data_dir(SCRIPT_NAME)
LOG_DIR = get_script_log_dir(SCRIPT_NAME)

# Default Arguments
DEFAULT_SEARCH_DATE = date.today().strftime("%Y-%m")

# Base URLs
FMS_SEARCH_URL = "https://www.state.gov/arms-sales-congressional-notifications"

# Data
FMS_HEADERS = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36',
}

FMS_PARAMS = {
    "coll_filter_month": None,
    "coll_filter_year": None
}