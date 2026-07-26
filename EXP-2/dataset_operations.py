import pandas as pd
import numpy as np

df = pd.read_csv("Crime.csv")
print(df.head(10))
print(df.tail(10))
print(df.info())

print("discriptive statistics")
print(df.describe())


sorted_df = df.sort_values(by="crmrte")
print(sorted_df.head(25))

filtered_df = df[df["crmrte"] > 0.01]
print(filtered_df.head())

renamed_df = df.rename(columns = {"crmrate":"Crime Rate"})

print(renamed_df.head())

dropped_df = df.drop(columns = "mix")

df["ids"] = np.arange(len(df))
print(df['ids'].head())

grp = df.groupby("year").mean(numeric_only = True)
print("grouped data")
print(grp)
print(grp.mean())

duplicaterm = df.drop_duplicates()
print("removed duplicates")
print(duplicaterm.head())

df_filled = df.fillna(0)
print("filled missing values")
print(df_filled.head())

print("value counts to :",df['county'].value_counts())

