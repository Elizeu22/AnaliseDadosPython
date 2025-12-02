
import pandas as pda
import polars as pl

df = pl.read_csv(r"customers.csv")
df = df.filter(pl.col("customer_state") == "CE")
print(df)
