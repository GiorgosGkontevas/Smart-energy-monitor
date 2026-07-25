def calculate_statistics(data):
    """
    Υπολογίζει βασικά στατιστικά ενός DataFrame.
    """

    total = data["Consumption_kWh"].sum()
    average = data["Consumption_kWh"].mean()
    maximum = data["Consumption_kWh"].max()
    minimum = data["Consumption_kWh"].min()

    return total, average, maximum, minimum