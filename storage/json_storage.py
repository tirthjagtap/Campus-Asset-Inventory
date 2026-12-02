
# Functions to save and load asset records using JSON

import json
from pathlib import Path

# Set the location of the JSON file
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "assets.json"


# Load asset records from the JSON file
def load_data():

    try:
        # Open the file in read mode
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        # Create an empty JSON file if it does not exist
        save_data([])
        return []

    except json.JSONDecodeError:
        # Display a message if the JSON file contains invalid data
        raise ValueError("The JSON file contains invalid data.")


# Save asset records into the JSON file
def save_data(records):

    # Open the file in write mode
    with open(DATA_FILE, "w") as file:
        json.dump(records, file, indent=4)
