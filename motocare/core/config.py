"""Environment-specific configuration. No third-party packages required."""
import os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = Path(os.environ.get('MOTOCARE_DATA_DIR', str(ROOT / 'data')))
TAX_RATE = 0.18
LOW_STOCK_LIMIT = 5
