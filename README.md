# ⚡ Smart Energy Monitor

A Python application that analyzes monthly energy consumption from CSV files.

## Features

- Load monthly CSV files
- Calculate total, average, minimum and maximum consumption
- Generate line charts
- Export energy reports
- Object-Oriented Programming (OOP)
- Error handling for invalid input

## Technologies

- Python
- Pandas
- Matplotlib

## Project Structure

```
Smart Energy Monitor/
│
├── data/
├── images/
├── reports/
├── src/
│   ├── energy_monitor.py
│   ├── csv_loader.py
│   ├── charts.py
│   ├── report.py
│   ├── statistics.py
│   └── main.py
│
├── requirements.txt
└── README.md
```

## Example

Run:

```bash
python src/main.py
```

Choose a month:

```
march
```

The program will:

- Load the data
- Calculate statistics
- Generate a chart
- Export a report