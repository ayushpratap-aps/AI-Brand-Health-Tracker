
import pandas as pd
from pathlib import Path

# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "raw" / "reviews_all_GenAI.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Display basic information
print("DATASET LOADED SUCCESSFULLY!")
print("--------------------------------")

print("Number of rows and columns:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 reviews:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())


print("\nREVIEW COUNT BY AI APP:")
print(df["app_name"].value_counts())

print("\nSTAR RATING DISTRIBUTION:")
print(df["score"].value_counts().sort_index())

print("\nLANGUAGE DISTRIBUTION:")
print(df["scrape_lang"].value_counts())

print("\nCOUNTRY DISTRIBUTION:")
print(df["scrape_country"].value_counts())
