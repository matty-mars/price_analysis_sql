from world_bank_cleaner import read_and_clean_wb
import pandas as pd
import sqlite3


broad_money = read_and_clean_wb(
    "/Users/mattmartinez/Downloads/econ_research/price_analysis_sql/data/country_broad_money.csv"
    )

con = sqlite3.connect("broad_money.db")

broad_money.to_sql("broad_money", con, if_exists="replace", index=False)

con.close()

inflation = read_and_clean_wb(
    "/Users/mattmartinez/Downloads/econ_research/price_analysis_sql/data/country_inflation.csv"
    )

con = sqlite3.connect("inflation.db")

inflation.to_sql("inflation", con, if_exists="replace", index=False)

con.close()
