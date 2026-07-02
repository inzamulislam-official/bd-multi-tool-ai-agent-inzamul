import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DB_DIR = BASE_DIR / "database"

institutions_csv = DATA_DIR / "institutions.csv"

hospitals_csv = DATA_DIR / "hospitals.csv"

restaurants_csv = DATA_DIR / "restaurants.csv"

institutions_db = DB_DIR / "institutions.db"

hospitals_db = DB_DIR / "hospitals.db"

restaurants_db = DB_DIR / "restaurants.db"

institutions_df = pd.read_csv(institutions_csv)
print(institutions_df.head())
print(institutions_df.columns)
print(institutions_df.dtypes)
print(institutions_df.isnull().sum())

hospitals_df = pd.read_csv(hospitals_csv)
print(hospitals_df.head())
print(hospitals_df.columns)
print(hospitals_df.dtypes)
print(hospitals_df.isnull().sum())

restaurants_df = pd.read_csv(restaurants_csv)
print(restaurants_df.head())
print(restaurants_df.columns)
print(restaurants_df.dtypes)
print(restaurants_df.isnull().sum())


conn = sqlite3.connect(institutions_db)

institutions_df.to_sql(
    "institutions",
    conn,
    if_exists="replace",
    index=False
)
conn.close()

conn = sqlite3.connect(hospitals_db)

hospitals_df.to_sql(
    "hospitals",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

conn = sqlite3.connect(restaurants_db)

restaurants_df.to_sql(
    "restaurants",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print(institutions_df.columns)
print(hospitals_df.columns)
print(restaurants_df.columns)


institutions_df.columns = [
    "name",
    "eiin",
    "institution_type",
    "division_id",
    "division",
    "district_id",
    "district",
    "thana_id",
    "thana",
    "union_id",
    "union_name",
    "mauza_id",
    "mauza_name",
    "area_status",
    "geographical_status",
    "address",
    "post",
    "management_type",
    "mobile",
    "student_type",
    "education_level",
    "affiliation",
    "mpo_status"
]

hospitals_df.columns = [
    "id",
    "name",
    "name_bn",
    "code",
    "agency",
    "type",
    "division",
    "district",
    "city_corporation",
    "upazila",
    "paurasava",
    "union_name",
    "private"
]


hospitals_df.columns = [
    "id",
    "name",
    "name_bn",
    "code",
    "agency",
    "type",
    "division",
    "district",
    "city_corporation",
    "upazila",
    "paurasava",
    "union_name",
    "private"
]


restaurants_df.columns = [
    "place_id",
    "name",
    "latitude",
    "longitude",
    "rating",
    "review_count",
    "affluence",
    "address"
]


institutions_df["eiin"] = institutions_df["eiin"].astype(int)


hospitals_df["private"] = hospitals_df["private"].astype(int)


restaurants_df["rating"] = restaurants_df["rating"].astype(float)


