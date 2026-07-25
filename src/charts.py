from pathlib import Path
from datetime import datetime
import matplotlib.pyplot as plt


def create_line_chart(data):

    project_folder = Path(__file__).resolve().parent.parent
    images_folder = project_folder / "images"

    images_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")

    chart_path = images_folder / f"line_chart_{timestamp}.png"

    plt.figure(figsize=(8, 4))

    plt.plot(
        data["Date"],
        data["Consumption_kWh"],
        marker="o"
    )

    plt.title("Energy Consumption")
    plt.xlabel("Date")
    plt.ylabel("Consumption (kWh)")
    plt.grid(True)

    plt.tight_layout()

    plt.savefig(chart_path)

    print(f"Chart saved: {chart_path}")

    plt.show()