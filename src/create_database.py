from world_bank_cleaner import read_and_clean_wb
import sqlite3

# DataFrame for broad money using the function defined in the 
# world_bank_cleaner module
broad_money = read_and_clean_wb(
    "/Users/mattmartinez/Downloads/econ_research/price_analysis_sql/data/country_broad_money.csv"
    )

# Database for broad money
con = sqlite3.connect("broad_money.db")

broad_money.to_sql("broad_money", con, if_exists="replace", index=False)

con.close()


# DataFrame for inflation using the function defined in the world_bank_cleaner
# module
inflation = read_and_clean_wb(
    "/Users/mattmartinez/Downloads/econ_research/price_analysis_sql/data/country_inflation.csv"
    )

# Databased for inflation
con = sqlite3.connect("inflation.db")

inflation.to_sql("inflation", con, if_exists="replace", index=False)

con.close()
