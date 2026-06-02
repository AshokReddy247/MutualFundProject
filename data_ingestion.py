import pandas as pd
import os

folder_path = "data/raw"

for file in os.listdir(folder_path):

    if file.endswith(".csv"):

        print("\n" + "="*50)
        print("FILE:", file)

        filepath = os.path.join(folder_path, file)

        df = pd.read_csv(filepath)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())