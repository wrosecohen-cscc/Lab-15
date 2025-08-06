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

#
path = Path('data/OHRU.csv')

#
lines = path.read_text(encoding='utf-8').splitlines()
reader = csv.reader(lines)