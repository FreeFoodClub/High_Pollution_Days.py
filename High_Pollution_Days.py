import pandas as pd

CSV_IN   = "Satellite_re-entry_data.csv"
CSV_OUT  = "High_Al2o3_days.csv"
THRESH   = 400 # kg Al₂O₃

# Read the columns we need
df = pd.read_csv(CSV_IN, usecols=["DECAY_EPOCH","RCS_SIZE","SOURCE"])
df = df[df["SOURCE"] == "decay_msg"].copy()

# Parse date
df["date"] = pd.to_datetime(df["DECAY_EPOCH"], errors="coerce").dt.date
df = df.dropna(subset=["date"])

# Calculate mass of emission (>400kg would be considered high emission)
mass_map = {"SMALL": 2, "MEDIUM": 70, "LARGE": 800, "MEDIUM/LARGE": 400}
df["MASS_kg"] = df["RCS_SIZE"].map(mass_map).fillna(70)
df["Al2O3_kg"] = 0.12 * df["MASS_kg"]

# Daily sum
daily = df.groupby("date")["Al2O3_kg"].sum().sort_values(ascending=False)

# Filter for high emission days and save to High_Al2o3_days.csv
qualifying = daily[daily >= THRESH].sort_index()
qualifying.to_csv(CSV_OUT, header=["al2o3_kg"])
