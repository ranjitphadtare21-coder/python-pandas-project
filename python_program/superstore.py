import pandas as pd

def load_data(file_path):
    try:
        df = pd.read_csv(file_path)
        print("✅ Data loaded successfully")
        return df
    except Exception as e:
        print("❌ Error loading file:", e)
        return None


def basic_checks(df):
    print("\n🔍 Basic Info")
    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("Data Types:\n", df.dtypes)
    print("Null Values:\n", df.isnull().sum())


def clean_data(df):
    # Drop rows with missing critical values
    df = df.dropna(subset=["Region", "Sales"])

    # Ensure correct data type
    df["Sales"] = pd.to_numeric(df["Sales"], errors='coerce')

    # Apply filters
    df = df[(df["Region"] == "West") & (df["Sales"] > 1000)]

    return df


def save_data(df, output_path):
    df.to_csv(output_path, index=False)
    print(f"\n💾 Cleaned data saved to {output_path}")


# 🔹 Main execution
file_path = "superstore_sales_dataset.csv"
output_path = "clean_data.csv"

df = load_data(file_path)

if df is not None:
    basic_checks(df)
    cleaned_df = clean_data(df)

    print("\n📊 Preview:")
    print(cleaned_df.head())

    save_data(cleaned_df, output_path)