from pathlib import Path
from energy_monitor import EnergyMonitor


def main():

    print("===== SMART ENERGY MONITOR =====\n")

    monitor = EnergyMonitor()

    project_folder = Path(__file__).resolve().parent.parent
    data_folder = project_folder / "data"

    while True:

        month = input(
            "Choose a month "
            "(january, february, march, april): "
        ).lower()

        try:

            monitor.load_data(data_folder / f"{month}.csv")

            break

        except FileNotFoundError:

            print("\nInvalid month!")
            print("Please try again.\n")

    monitor.calculate_statistics()
    monitor.display_statistics()
    monitor.create_chart()
    monitor.create_report()

    print("\nSmart Energy Monitor completed successfully!")


if __name__ == "__main__":
    main()