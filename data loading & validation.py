import json                     # Used to load JSON-formatted data
import pandas as pd             # Used for data manipulation and analysis

with open("../data/raw/complaints.json") as f:
    data = json.load(f)         # Load JSON data into Python

df = pd.DataFrame(data)         # Convert to DataFrame
df.info()                       # Inspect structure and data types
df.isnull().sum()               # Identify missing values
