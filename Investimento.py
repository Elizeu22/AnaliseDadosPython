
import pandas as pda
import polars as pl

df = pl.read_csv(r"C:\DSA\customers.csv")
df = df.filter(pl.col("customer_state") == "CE")
print(df)
