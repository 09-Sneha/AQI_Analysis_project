import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "aqi_clean.csv")

def load_data(path: str = DATA_PATH) -> pd.DataFrame:
    """Load AQI dataset from the given CSV path."""
    df = pd.read_csv(path, parse_dates=["Date"])
    return df

def basic_summary(df: pd.DataFrame) -> None:
    """Print basic information about the dataset."""
    print("=== BASIC INFO ===")
    print(df.info())
    print("\n=== FIRST 5 ROWS ===")
    print(df.head())
    print("\n=== SUMMARY STATS (AQI Value) ===")
    print(df["AQI Value"].describe())

    print("\nTotal rows:", len(df))
    print("Number of countries:", df["Country"].nunique())
    print("Date range:", df["Date"].min().date(), "to", df["Date"].max().date())

def average_aqi_by_country(df: pd.DataFrame) -> pd.DataFrame:
    """Return average AQI per country sorted from best to worst air quality."""
    result = (
        df.groupby("Country")["AQI Value"]
        .mean()
        .reset_index()
        .sort_values("AQI Value")
        .reset_index(drop=True)
    )
    return result

def top_n_clean_countries(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Countries with lowest average AQI (cleanest air)."""
    return average_aqi_by_country(df).head(n)

def top_n_polluted_countries(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    """Countries with highest average AQI (most polluted)."""
    return average_aqi_by_country(df).tail(n).iloc[::-1].reset_index(drop=True)

def daily_trend_for_country(df: pd.DataFrame, country: str) -> pd.DataFrame:
    """Daily average AQI for a specific country."""
    cdf = df[df["Country"] == country]
    trend = (
        cdf.groupby("Date")["AQI Value"]
        .mean()
        .reset_index()
        .sort_values("Date")
    )
    return trend

def plot_daily_trend(df: pd.DataFrame, country: str) -> None:
    """Plot daily AQI trend for a given country."""
    trend = daily_trend_for_country(df, country)
    if trend.empty:
        print(f"No data found for country: {country}")
        return
    plt.figure()
    plt.plot(trend["Date"], trend["AQI Value"])
    plt.title(f"Daily Average AQI - {country}")
    plt.xlabel("Date")
    plt.ylabel("AQI Value")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def aqi_status_distribution(df: pd.DataFrame) -> pd.Series:
    """Return count of each AQI status category."""
    return df["Status"].value_counts()

def main():
    df = load_data()
    basic_summary(df)

    print("\n=== TOP 10 CLEANEST COUNTRIES (Lowest average AQI) ===")
    print(top_n_clean_countries(df))

    print("\n=== TOP 10 MOST POLLUTED COUNTRIES (Highest average AQI) ===")
    print(top_n_polluted_countries(df))

    print("\n=== AQI STATUS DISTRIBUTION ===")
    print(aqi_status_distribution(df))

    # Example: show trend for India if present
    if "India" in df["Country"].unique():
        print("\nPlotting daily AQI trend for India...")
        try:
            plot_daily_trend(df, "India")
        except Exception as e:
            # In some environments plots may not display
            print("Could not display plot:", e)

if __name__ == "__main__":
    main()
