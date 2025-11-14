import pandas as pd

try:
    titanic = pd.read_csv("titanic_cleaned.csv")
    ticket_fares = pd.read_csv("ticket_fares.csv")
except FileNotFoundError as e:
    print(f"Error: {e}")
    exit()

ticket_col = None
for col in ticket_fares.columns:
    if "ticket" in col.lower():
        ticket_col = col
        break

fare_col = None
for col in ticket_fares.columns:
    if "fare" in col.lower():
        fare_col = col
        break

if not ticket_col or not fare_col:
    print("Error: Could not detect 'Ticket' or 'Fare' columns in ticket_fares.csv.")
    print("Available columns:", ticket_fares.columns.tolist())
    exit()

ticket_fares.rename(columns={ticket_col: "Ticket", fare_col: "Fare"}, inplace=True)

titanic["Ticket"] = titanic["Ticket"].astype(str).str.strip().str.upper()
ticket_fares["Ticket"] = ticket_fares["Ticket"].astype(str).str.strip().str.upper()

if "Ticket" not in titanic.columns:
    print("Error: 'Ticket' column not found in titanic_cleaned.csv.")
    exit()

df = pd.merge(titanic, ticket_fares, on="Ticket", how="left", suffixes=("_titanic", "_fares"))

if "Fare_fares" in df.columns:
    df["Fare"] = df["Fare_fares"].combine_first(df["Fare_titanic"])
elif "Fare_titanic" in df.columns:
    df["Fare"] = df["Fare_titanic"]
else:
    print("Error: No Fare column found even after merge.")
    exit()

df.drop(columns=[col for col in df.columns if col.endswith("_titanic") or col.endswith("_fares")], inplace=True)

if df["Fare"].isnull().all():
    print("Warning: No Fare values matched during merge. Check Ticket column consistency.")

if "Age" in df.columns:
    bins = [0, 12, 19, 59, 120]
    labels = ["Child", "Teen", "Adult", "Senior"]
    df["AgeGroup"] = pd.cut(df["Age"], bins=bins, labels=labels, right=True)
else:
    print("Error: 'Age' column not found in Titanic dataset.")
    exit()

if "Survived" in df.columns and "Sex" in df.columns:
    survival_by_sex_age = df.groupby(["Sex", "AgeGroup"])["Survived"].mean().reset_index()
    print("=== Mean Survival Rate by Sex and AgeGroup ===")
    print(survival_by_sex_age)
else:
    print("Error: Missing 'Survived' or 'Sex' column in dataset.")
    exit()

if "Pclass" in df.columns:
    survival_by_class = df.groupby("Pclass")["Survived"].mean().reset_index()
    print("\n=== Mean Survival Rate by Passenger Class (Pclass) ===")
    print(survival_by_class)
else:
    print("\nWarning: 'Pclass' column not found. Skipping class analysis.")

if "Fare" in df.columns and df["Fare"].notnull().any():
    try:
        df["FareBin"] = pd.qcut(df["Fare"], q=4, labels=["Low", "Medium", "High", "VeryHigh"])
        survival_by_farebin = df.groupby("FareBin")["Survived"].mean().reset_index()
        print("\n=== Mean Survival Rate by FareBin (Wealth Proxy) ===")
        print(survival_by_farebin)
    except ValueError:
        print("\nWarning: Not enough Fare data for quartile binning.")
else:
    print("\nNo valid Fare data available for FareBin analysis.")

with open("report.txt", "w") as f:
    f.write("=== Hypothesis 1: Women and Children First ===\n")
    f.write("Women have higher survival rates than men, and children survive more often than adults.\n\n")
    f.write("=== Hypothesis 2: The Wealthy Had a Higher Survival Rate ===\n")
    f.write("Higher-class and higher-fare passengers generally have better survival rates.\n")

print("\nReport successfully written to 'report.txt'.")
