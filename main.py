import sys
import os

# 🔹 Ensure project root is in Python path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from scripts.data_cleaning import clean_data
from scripts.analysis import analyze_data
from scripts.visualization import create_charts


def main():
    print("🚀 E-commerce Data Analyzer Started\n")

    # Load & clean data
    df = clean_data()

    # Perform analysis
    analyze_data(df)

    # Create visualizations
    create_charts(df)

    print("\n✅ Project executed successfully")


if __name__ == "__main__":
    main()
