import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from pathlib import Path

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])


# Paths
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent   # cohort-analisys/

DATA_DIR: Path = PROJECT_ROOT / "data"

OUTPUTS_DIR: Path = PROJECT_ROOT / "output" 


# Constants
EXPECTED_COLUMNS: tuple[str, ...] = (
        "order_id",
        "customer_id",
        "order_date",
)
