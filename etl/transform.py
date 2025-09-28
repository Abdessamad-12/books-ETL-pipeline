import re 



def transform_data(df):
    # clean price column
    df['price'] = df['price'].str.replace('£', '').astype(float)
    # clean availability column

    df['in stock'] = df['availability'].str.contains("in stock", case=False, na=False)
    df['availability'] = df['availability'].str.strip()
    return df 

