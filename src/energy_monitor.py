from csv_loader import load_csv
from charts import create_line_chart
from report import create_report


class EnergyMonitor:

    def __init__(self):

        self.data = None
        self.total = 0
        self.average = 0
        self.maximum = 0
        self.minimum = 0

        print("Energy Monitor created!")

    def load_data(self, file_path):

        self.data = load_csv(file_path)

        print("Data loaded successfully!")

    def calculate_statistics(self):

        self.total = self.data["Consumption_kWh"].sum()
        self.average = self.data["Consumption_kWh"].mean()
        self.maximum = self.data["Consumption_kWh"].max()
        self.minimum = self.data["Consumption_kWh"].min()

    def display_statistics(self):

        print("\n===== ENERGY STATISTICS =====")
        print(f"Total consumption: {self.total:.2f} kWh")
        print(f"Average consumption: {self.average:.2f} kWh")
        print(f"Maximum consumption: {self.maximum:.2f} kWh")
        print(f"Minimum consumption: {self.minimum:.2f} kWh")

    def create_chart(self):

        create_line_chart(self.data)

    def create_report(self):

        create_report(
            self.total,
            self.average,
            self.maximum,
            self.minimum
        )