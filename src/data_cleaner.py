import pandas as pd

def clean_data(df):
    # Rename column for consistency
    df = df.rename(columns={"Title": "Product Name"})

    # Remove currency symbols and handle encoding (Â£ → £)
    df["Price"] = (
        df["Price"]
        .str.replace("Â", "", regex=False)
        .str.replace("£", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(float)
    )

    # Drop duplicates and missing values
    df = df.drop_duplicates().dropna()

    # Reset index for neatness
    df = df.reset_index(drop=True)

    return df
