import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analyze_personal_data():
    conn = sqlite3.connect("water.db")
    df = pd.read_sql_query("SELECT * FROM usage", conn)
    conn.close()

    if df.empty:
        print("No data found.")
        return

    print("\nYour Total Usage:", df['usage_liters'].sum(), "Liters")
    print("Average per entry:", round(df['usage_liters'].mean(), 2), "Liters")

    plt.figure(figsize=(7,4))
    df.groupby("category")["usage_liters"].sum().plot(kind='bar', color='skyblue')
    plt.title("Water Usage by Category")
    plt.ylabel("Liters")
    plt.grid(axis='y')
    plt.show()

def analyze_real_dataset(csv_path):
    df = pd.read_csv(csv_path)
    print("\nColumns:", df.columns.tolist())

    # Try to auto-detect date column
    for col in df.columns:
        if 'date' in col.lower():
            df[col] = pd.to_datetime(df[col])
            df.rename(columns={col: 'Date'}, inplace=True)
            break

    # If there's a column representing consumption
    for col in df.columns:
        if 'consumption' in col.lower() or 'usage' in col.lower():
            df.rename(columns={col: 'UsageLiters'}, inplace=True)
            break

    if 'UsageLiters' not in df.columns:
        print("⚠️ Could not find a 'UsageLiters' column automatically.")
        return

    # Plot time trend if date exists
    if 'Date' in df.columns:
        daily = df.groupby(df['Date'].dt.date)['UsageLiters'].sum()
        plt.figure(figsize=(8,5))
        daily.plot(marker='o')
        plt.title("Daily Water Consumption Trend (Real Dataset)")
        plt.xlabel("Date")
        plt.ylabel("Total Water Used (Liters)")
        plt.grid(True)
        plt.show()

    # Plot category-wise usage if exists
    for col in df.columns:
        if 'type' in col.lower() or 'category' in col.lower():
            plt.figure(figsize=(7,4))
            df.groupby(col)['UsageLiters'].sum().plot(kind='bar', color='lightcoral')
            plt.title(f"Consumption by {col}")
            plt.ylabel("Liters")
            plt.grid(axis='y')
            plt.show()
            break
