import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA = Path(r"C:\Users\MY HP\Desktop\disease outbreak trend anaylsis\new data\covid_main_cleaned.csv")
OUT = Path("analysis_output")
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["Date"])
required = {"Date", "State", "Confirmed", "Recovered", "Deceased", "Active"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

for col in ["Confirmed", "Recovered", "Deceased", "Active"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

# National daily trend: each state's figures are cumulative, so sum by date.
daily = df.groupby("Date", as_index=False).agg(
    Confirmed=("Confirmed", "sum"),
    Recovered=("Recovered", "sum"),
    Deceased=("Deceased", "sum"),
    Active=("Active", "sum")
).sort_values("Date")
daily["New_Confirmed_Estimate"] = daily["Confirmed"].diff().fillna(daily["Confirmed"])
daily["New_Recovered_Estimate"] = daily["Recovered"].diff().fillna(daily["Recovered"])
daily["New_Deaths_Estimate"] = daily["Deceased"].diff().fillna(daily["Deceased"])
daily.to_csv(OUT / "national_daily_trend.csv", index=False)

monthly = daily.assign(Year_Month=daily["Date"].dt.to_period("M").astype(str)).groupby(
    "Year_Month", as_index=False
).agg(New_Confirmed=("New_Confirmed_Estimate", "sum"), Confirmed=("Confirmed", "max"))
monthly.to_csv(OUT / "monthly_trend.csv", index=False)

latest_date = df["Date"].max()
latest = df[df["Date"] == latest_date].groupby("State", as_index=False).agg(
    Confirmed=("Confirmed", "max"), Recovered=("Recovered", "max"),
    Deceased=("Deceased", "max"), Active=("Active", "max")
).sort_values("Confirmed", ascending=False)
latest.to_csv(OUT / "state_summary_latest_date.csv", index=False)

season = daily.assign(Month_Name=daily["Date"].dt.month_name(), Month=daily["Date"].dt.month).groupby(
    ["Month", "Month_Name"], as_index=False
).agg(Average_Active=("Active", "mean"), Estimated_New_Cases=("New_Confirmed_Estimate", "sum"))
season.to_csv(OUT / "seasonal_pattern.csv", index=False)

plt.figure(figsize=(10, 5))
plt.plot(daily["Date"], daily["Confirmed"])
plt.title("India Cumulative Confirmed COVID-19 Cases")
plt.xlabel("Date"); plt.ylabel("Confirmed cases"); plt.tight_layout()
plt.savefig(OUT / "cumulative_cases.png", dpi=150); plt.close()

plt.figure(figsize=(10, 5))
plt.plot(daily["Date"], daily["New_Confirmed_Estimate"])
plt.title("Estimated Daily New Confirmed Cases")
plt.xlabel("Date"); plt.ylabel("Change in cumulative cases"); plt.tight_layout()
plt.savefig(OUT / "daily_new_cases.png", dpi=150); plt.close()

print("Analysis complete. Files saved in:", OUT.resolve())
print("Latest available date:", latest_date.date())
print("State summary saved for the latest date only (not cumulative sum across dates).")
