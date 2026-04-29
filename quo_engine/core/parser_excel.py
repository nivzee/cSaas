import pandas as pd


class ExcelParser:

    def parse(self, file_path):
        return pd.read_excel(file_path)
