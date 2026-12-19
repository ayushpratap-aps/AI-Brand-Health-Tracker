import pandas as pd

df = pd.read_csv("data/processed/theme_results.csv")

print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nResponse Quality column:")
print(df["Response Quality"].value_counts())

print("\nSample records:")
print(
    df[["app_name", "content", "Response Quality"]]
    .head(3)
    .to_string(index=False)
)