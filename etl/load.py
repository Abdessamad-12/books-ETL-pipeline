from sqlalchemy import create_engine
import logging

log = logging.getLogger(__name__)



def load_data(df, table_name="books"):
    try:

        engine = create_engine("postgresql+psycopg2://postgres:postgres@localhost:5432/etl_db")

        df.to_sql(table_name, engine, if_exists="replace", index=False)
        print(f"Data loaded into table {table_name}")
    except Exception as e:
        log.error(f"Error loading data: {e}")
        print(f"Error loading data: {e}")
