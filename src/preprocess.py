import os
import pandas as pd

def load_data():
    # Get project root
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    # Correct CSV path
    DATA_PATH = os.path.join(BASE_DIR, "data", "movies.csv")

    # Read dataset
    df = pd.read_csv(DATA_PATH)

    # Keep only required columns
    columns = [
        "title",
        "genres",
        "keywords",
        "cast",
        "director",
        "overview"
    ]

    df = df[columns]

    # Fill missing values
    df.fillna("", inplace=True)

    return df