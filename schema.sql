CREATE TABLE countries (
    country_id INT PRIMARY KEY,
    country_name TEXT NOT NULL
    country_code TEXT
);

CREATE TABLE economic_indicators (
    country_id INTEGER NOT NULL,
    year INTEGER NOT NULL,
    inflation REAL,
    broad_money REAL,
    
    PRIMARY KEY (country_id, year),

    FOREIGN KEY (country_id)
        REFERENCES countries(country_id)
);