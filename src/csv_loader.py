import pandas as pd


def load_csv(file_path):
    """
    Διαβάζει ένα CSV και επιστρέφει ένα DataFrame.
    """

    data = pd.read_csv(file_path)

    return data