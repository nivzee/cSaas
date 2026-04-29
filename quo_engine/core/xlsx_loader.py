import pandas as pd


class XLSXLoader:

    def load(self, file_path: str):

        df = pd.read_excel(file_path, header=None)

        # 🔥 tìm dòng header đúng
        header_row = None

        for i, row in df.iterrows():
            if row.astype(str).str.contains("ID|Name|Price", case=False).any():
                header_row = i
                break

        if header_row is not None:
            df.columns = df.iloc[header_row]
            df = df.drop(index=range(header_row + 1))
        else:
            df.columns = df.iloc[0]
            df = df.drop(index=0)

        return df.to_dict(orient="records")
