from sqlalchemy import create_engine
import pandas as pd

DB_USER = "root"
DB_PASSWORD = "kaushikmysql"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "ecommerce"

engine = create_engine(
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)


def get_data(query):
    return pd.read_sql(query, engine)