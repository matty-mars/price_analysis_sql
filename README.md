# price_analysis_sql (in-progress)

A simple analysis of price levels flucatuations (inflation) and velocity of 
money measures (broad money) using of SQLite. Exploring when changes in the 
money supply result in proportional changes in inflation, or are absorbed by 
changes in the velocity of money, as reflected in changes in bank reserves and
interest rates. Specifically considering the post-2000 landscape of the United
States. 

- FRED: M2 Money Stock, M2 Velocity of Money, CPI, Real GDP, Federal Funds 
rate, Fed Total Assets
- FDIC: Loan-to-Deposit Ratios, Reserve-to-Asset Ratios
- BLS: 
- World Bank: country-level inflation, country-level broad money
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
- helpers.py: a collection of helper functions to clean and analyze data. 

- README.md: this file. 
