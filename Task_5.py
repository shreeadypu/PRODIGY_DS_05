import argparse
import pandas as pd
from pathlib import Path
def main():
    # Path to your sample CSV
    csv_path = "sample_us_accidents.csv"   # <-- use the sample file we created
    
    from pathlib import Path

def ensure_dirs():
    """Create output folders if they don't exist"""
    Path("outputs/figures").mkdir(parents=True, exist_ok=True)
    Path("outputs/tables").mkdir(parents=True, exist_ok=True)
    Path("outputs/maps").mkdir(parents=True, exist_ok=True)


    # Basic sanity filter: drop missing times or coords
    df = df.dropna(subset=["Start_Time", "Start_Lat", "Start_Lng"])

    # Time analysis
    analyze_time_patterns(df)

    # Weather analysis
    analyze_weather(df)

    # Road environment
    analyze_road_environment(df)

    # Hotspot map
    build_hotspot_map(df)

    # Quick multi-factor table: Hour x Weather x Severity (share sev≥3)
    if set(["hour", "weather_simple", "Severity"]).issubset(df.columns):
        df["sev3plus"] = df["Severity"] >= 3
        mix = (
            df.groupby(["hour","weather_simple"])["sev3plus"]
              .mean()
              .unstack("weather_simple")
              .sort_index()
              .round(3)
        )
        write_table(mix, "sev3plus_rate_hour_by_weather")

    print("\nDone! Check the outputs/ folder for charts, tables, and the hotspot map.")


if __name__ == "__main__":
    main()
