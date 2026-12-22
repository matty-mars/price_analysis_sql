import pandas as pd

def read_and_clean_wb(filename):
    """
    
    """
    df = pd.read_csv(filename)

    df.drop(
        columns=[
            "Country Code", "Country Code", "Indicator Name", "Indicator Code", 
            "Unnamed: 70"
            ], 
        inplace=True
        )

    df = df.melt(
        id_vars="Country Name",
        var_name="year",
        value_name="broad_money"
    )

    df["year"] = df["year"].astype(int)
    df = df.rename(columns={"Country Name":"country_name"})
    df = df.dropna()

    return df