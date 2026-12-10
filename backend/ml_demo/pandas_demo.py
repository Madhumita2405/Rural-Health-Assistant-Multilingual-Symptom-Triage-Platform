"""
Rural Health Assistant - Educational Data Analysis Demonstration (Pandas & NumPy)

This standalone script demonstrates how community health data and health topics
can be loaded, processed, filtered, and aggregated using Pandas and NumPy.
This script is designed for student college project presentations and viva explanations.
"""

import os
import pandas as pd
import numpy as np

def run_pandas_demonstration():
    print("=" * 65)
    print("  RURAL HEALTH ASSISTANT - DATA ANALYSIS (PANDAS & NUMPY)")
    print("=" * 65)

    # 1. Locate and Load the CSV file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(current_dir, "..", "data", "health_topics.csv")

    if not os.path.exists(csv_path):
        print(f"Error: CSV file not found at {csv_path}")
        return

    print(f"\n[Step 1] Loading health topics dataset from:\n  -> {csv_path}")
    df = pd.read_csv(csv_path)

    # 2. Display Dataset Overview
    print("\n[Step 2] Overview of Health Topics Dataset:")
    print(f"Total topics recorded: {len(df)}")
    print(f"Columns in dataset: {list(df.columns)}")
    print("\n--- First 3 Records (head) ---")
    print(df[['id', 'title', 'category']].head(3).to_string(index=False))

    # 3. Categorization & Aggregation
    print("\n[Step 3] Topic Distribution by Health Category:")
    category_counts = df['category'].value_counts()
    print(category_counts.to_string())

    # 4. NumPy Demonstration: Percentage Calculation
    print("\n[Step 4] NumPy Educational Calculation (Category Proportions):")
    counts_array = category_counts.values
    total_topics = np.sum(counts_array)
    percentages = np.round((counts_array / total_topics) * 100, 2)

    breakdown_df = pd.DataFrame({
        "Category": category_counts.index,
        "Topic Count": counts_array,
        "Percentage (%)": percentages
    })
    print(breakdown_df.to_string(index=False))

    # 5. Filtering Demonstration
    print("\n[Step 5] Filtering Demonstration (Category == 'Infections'):")
    infections_filter = df[df['category'] == 'Infections']
    print(infections_filter[['id', 'title']].to_string(index=False))

    print("\n" + "=" * 65)
    print("Demonstration completed successfully!")
    print("=" * 65)

if __name__ == "__main__":
    run_pandas_demonstration()
