
import pandas as pd
import os

class DataProcessor:
    def __init__(self, df_alloc, df_financial):
        self.df_alloc = df_alloc.copy()
        self.df_financial = df_financial.copy()
        self.save_path = "processed/"

    def save_processed_data(self):
        os.makedirs(self.save_path, exist_ok=True)
        self.df_alloc.to_csv(self.save_path + "allocations.csv", index=False)
        self.df_financial.to_csv(self.save_path + "financial.csv", index=False)
