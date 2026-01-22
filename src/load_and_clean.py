import pandas as pd

def load_data(path="data/remote_work_productivity.csv"):
    df = pd.read_csv(path)
    print("Dataset shape:", df.shape)
    print(df.head())
    return df

def clean_data(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    if "survey_date" in df.columns:
        df["survey_date"] = pd.to_datetime(df["survey_date"], errors="coerce")

    categorical_cols = [
        "gender", "education_level", "marital_status", "has_children",
        "location_type", "department", "job_level", "company_size",
        "industry", "internet_speed_category"
    ]

    for col in categorical_cols:
        if col in df.columns:
            df[col] = df[col].astype("category")

    df.to_csv("output/cleaned_data.csv", index=False)
    print("Cleaned dataset saved → output/cleaned_data.csv")

    return df

if __name__ == "__main__":
    df = load_data()
    df = clean_data(df)
