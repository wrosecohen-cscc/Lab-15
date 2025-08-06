"""
Lab15_wrosecohen_1.py
Willa Rose-Cohen

    This program reads national unemployment data from a CSV file and plots the
unemployment rate over time using matplotlib. The data comes from the FRED
Economic Data site. The x-axis represents time (using datetime objects), and
the y-axis shows the unemployment rate as a percentage.

August 6, 2025
"""

from pathlib import Path
import csv
from datetime import datetime
import matplotlib.pyplot as plt

def read_csv(filepath):
    """Reads a CSV file and returns a CSV reader object."""
    # Define file path.
    path = Path(filepath)

    # Read and split file lines.
    lines = path.read_text(encoding='utf-8').splitlines()
    reader = csv.reader(lines)
    return reader

def print_column_indexes(header_row,):
    """Prints the index and name of each column in the header row."""
    print("Column indexes:")
    for index, column_header in enumerate(header_row):
        print(index, column_header)

def extract_unemployment_data(reader):
    """Extracts dates and unemployment rates from CSV reader."""
    dates, rates = [], []
    for row in reader:
        try:
            current_date = datetime.strptime(row[0], '%Y-%m-%d')
            rate = float(row[1])
        except ValueError:
            print(f"Missing or invalid data for {row}")
        else:
            dates.append(current_date)
            rates.append(rate)
    return dates, rates

def plot_unemployment(dates, rates):
    """Plots unemployment rate data over time using matplotlib."""
    plt.style.use('seaborn-v0_8')
    fig, ax = plt.subplots()
    ax.plot(dates, rates, color='blue')

    # Format plot. 
    ax.set_title("US Unemployment Rate Over Time", fontsize=20)
    ax.set_xlabel("Date", fontsize=14)
    ax.set_ylabel("Unemployment Rate (%)", fontsize=14)
    fig.autofmt_xdate()
    ax.tick_params(labelsize=12)

    plt.tight_layout()
    plt.show()

def main():
    """Main function to read CSV data, extract unemployment rates, and plot them."""
    reader = read_csv('data/OHRU.csv')
    header_row = next(reader)
    print_column_indexes(header_row)
    dates, rates = extract_unemployment_data(reader)
    plot_unemployment(dates, rates)

if __name__ == "__main__":
    main()
