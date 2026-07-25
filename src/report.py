from datetime import datetime


def create_report(total, average, maximum, minimum):

    current_date = datetime.now().strftime("%Y-%m-%d")

    report_name = f"../reports/report_{current_date}.txt"

    with open(report_name, "w") as file:

        file.write("==============================\n")
        file.write("SMART ENERGY MONITOR REPORT\n")
        file.write("==============================\n\n")

        file.write(f"Date: {current_date}\n\n")

        file.write(f"Total Consumption : {total:.2f} kWh\n")
        file.write(f"Average Consumption : {average:.2f} kWh\n")
        file.write(f"Maximum Consumption : {maximum:.2f} kWh\n")
        file.write(f"Minimum Consumption : {minimum:.2f} kWh\n")

    print(f"\nReport created: {report_name}")