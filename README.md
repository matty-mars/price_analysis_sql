# price_analysis_sql (in-progress)

A simple analysis of price levels flucatuations (inflation) with velocity of 
money measures (broad money) using of SQLite. 

--------------------------------------------------------------------

data/
- country_broad_money.csv: panel data on broad money (% of GDP) data, sourced
from the World Bank: https://data.worldbank.org/indicator/FM.LBL.BMNY.GD.ZS
- country_inflation.csv: panel data on inflation (consumer prices, % annual)
data, sourced from the World Bank: 
https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG

sql/


src/
- analysis.py: 
- broad_money.db: sql database of country-level broad money data.
- create_database.py: module to construct the sql databases.
- inflation.db: sql database of country-level inflation data.
- world_bank_cleaner.py: module of a function to read and clean world bank csv
data using pandas. 

- README.md: this file. 
