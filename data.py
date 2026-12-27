from pathlib import Path
import pandas as pd

FILE_PATH = Path(__file__).parent / "data" / "/home/asadullah/aI & DATA SCIENCE/dashboard/data/WHO-COVID-19-global-daily-data.csv"

def load_data():
    return pd.read_csv(FILE_PATH)