"""Step 12: open the main dataset and look at what's inside."""
from pathlib import Path   # builds file paths that work on any computer
import pyreadr             # reads R's .rds files

# This script lives in  dengue/dengue-climate-explorer/analysis/
# parents[2] climbs up three levels to  dengue/ , then down into data/data/
DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "data"
file = DATA_DIR / "dengue_temp_limited.rds"

result = pyreadr.read_r(str(file))   # an .rds file holds one R object
df = next(iter(result.values()))     # take that object out as a pandas table

print(f"Rows: {len(df):,}   Columns: {df.shape[1]}")
print(f"Memory used: {df.memory_usage(deep=True).sum() / 1e6:.0f} MB\n")

print("COLUMNS AND THEIR TYPES")
print(df.dtypes.to_string())

print("\nFIRST 5 ROWS")
print(df.head().to_string())

print("\nROWS PER COUNTRY")
print(df["country"].value_counts().to_string())
