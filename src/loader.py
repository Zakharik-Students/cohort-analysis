from pathlib import Path
import pandas as pd
from sqlalchemy import Engine, text
from config import SQL_SCHEMA, SQL_COHORTS, EXPECTED_COLUMNS


def read_csv(path) -> pd.DataFrame:
    try:
        return pd.read_csv(path, parse_dates=["order_date"])

    except FileNotFoundError as e:
        raise FileNotFoundError(f"Could't find CSV file as '{path}'.") from e
    except pd.errors.EmptyDataError as e:
        raise ValueError(f"The file at '{path}' is empty") from e
    except pd.errors.ParserError as e:
        raise ValueError(f"Could't parse data from '{path}' - check format") from e
    except ValueError as e:
        raise ValueError(
                f"Missing required 'order_date' or invalid csv in '{path}'"
        ) from e
    except Exception as e:
        raise RuntimeError(f"Unexpected error reading '{path}': {e}") from e


def validate(orders_df: pd.DataFrame) -> pd.DataFrame:
    missing = set(EXPECTED_COLUMNS) - set(orders_df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if orders_df.isna().any().any():
        raise ValueError(f"Missing values. CSV contain Nans")
    return orders_df[["order_id", "customer_id", "order_date"]]


def load_orders(orders_df: pd.DataFrame, engine: Engine) -> None:
    with engine.begin() as conn:
        conn.execute(text(SQL_SCHEMA.read_text()))    # create table by schema
        conn.execute(text("TRUNCATE TABLE orders;"))   # clear table 
        orders_df.to_sql("orders",
                         con=conn,
                         if_exists="append",
                         index=False)  # load data in table


def fetch_cohorts(engine: Engine) -> pd.DataFrame:
    with engine.begin() as conn:
        orders = pd.read_sql(text(SQL_COHORTS.read_text()), conn)
    return orders

