import pandas as pd
import numpy as np
from pathlib import Path

INPUT_CSV = "Titanic-Dataset.csv"
OUTPUT_CSV = "titanic_cleaned.csv"
INSPECT_REPORT = "inspect_report.txt"

def generate_inspect_report(df: pd.DataFrame, path: str):
    lines = []
    lines.append(f"DataFrame shape: {df.shape}")
    lines.append("")
    lines.append(f"{'column':30} {'dtype':15} {'#missing':10} {'% missing':10}")
    lines.append("-" * 70)
    total = len(df)
    for col in df.columns:
        dtype = df[col].dtype
        n_missing = df[col].isna().sum()
        pct_missing = 0.0 if total == 0 else (n_missing / total) * 100
        lines.append(f"{col:30} {str(dtype):15} {n_missing:10d} {pct_missing:9.2f}%")
    content = "\n".join(lines)
    Path(path).write_text(content)
    print(f"Inspect report written to: {path}")
    print(content[:1000])  

def main():
    try:
        df = pd.read_csv(INPUT_CSV)
    except FileNotFoundError:
        raise FileNotFoundError(f"Could not find {INPUT_CSV}. Put it in the working directory or update the path.")
    print("Loaded dataset with shape:", df.shape)

    generate_inspect_report(df, INSPECT_REPORT)


    cabin_missing_pct = df['Cabin'].isna().mean() * 100 if 'Cabin' in df.columns else 0.0
    print(f"Cabin missing: {cabin_missing_pct:.2f}%")
    if 'Cabin' in df.columns and cabin_missing_pct > 70:
        df = df.drop(columns=['Cabin'])
        print("Dropped 'Cabin' column because > 70% missing.")
    else:
        print("'Cabin' column kept.")

    if 'Embarked' in df.columns:
        if df['Embarked'].isna().sum() > 0:
            mode_embarked = df['Embarked'].mode(dropna=True)
            if len(mode_embarked) > 0:
                fill_value = mode_embarked.iloc[0]
            else:
                fill_value = 'S'
            df['Embarked'] = df['Embarked'].fillna(fill_value)
            print(f"Filled missing 'Embarked' with mode: {fill_value}")
        else:
            print("No missing values in 'Embarked' to fill.")
    else:
        print("'Embarked' column not present.")

    if 'Age' in df.columns:
   
        overall_median_age = df['Age'].median(skipna=True)
        print(f"Overall median age (fallback): {overall_median_age}")

        if 'Pclass' in df.columns and 'Sex' in df.columns:
            group_medians = df.groupby(['Pclass', 'Sex'])['Age'].transform('median')
            group_medians_filled = group_medians.fillna(overall_median_age)
            df['Age'] = df['Age'].fillna(group_medians_filled)
            df['Age'] = df['Age'].fillna(overall_median_age)
            print("Filled missing 'Age' using median by (Pclass, Sex), fallback to overall median.")
        else:
            df['Age'] = df['Age'].fillna(overall_median_age)
            print("Pclass or Sex not available. Filled missing 'Age' with overall median.")

        if df['Age'].isna().any():
            df['Age'] = df['Age'].fillna(overall_median_age)
        df['Age'] = df['Age'].round().astype('int64')
        print("Converted 'Age' to int64.")
    else:
        print("'Age' column not present.")

    sibsp = df['SibSp'] if 'SibSp' in df.columns else pd.Series(0, index=df.index)
    parch = df['Parch'] if 'Parch' in df.columns else pd.Series(0, index=df.index)
    df['FamilySize'] = sibsp.fillna(0).astype(int) + parch.fillna(0).astype(int)
    df['IsAlone'] = (df['FamilySize'] == 0).astype(int)
    print("Created 'FamilySize' and 'IsAlone' features.")

    generate_inspect_report(df, "inspect_report_after_cleaning.txt")

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Cleaned dataset saved to: {OUTPUT_CSV}")
    print("Final DataFrame shape:", df.shape)

if __name__ == "__main__":
    main()
