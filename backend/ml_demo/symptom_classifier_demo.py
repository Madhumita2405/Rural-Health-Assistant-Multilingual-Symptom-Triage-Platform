"""
Rural Health Assistant - Educational Machine Learning Demonstration (Scikit-Learn)

IMPORTANT DISCLAIMER:
---------------------
This script is strictly an educational computer science demonstration
for a college viva / presentation showing how Decision Tree Classifiers work.
This model is NEVER used for medical diagnosis, clinical decisions,
or connected to the Rural Health Assistant live chatbot.
"""

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def run_ml_demonstration():
    print("=" * 65)
    print("  RURAL HEALTH ASSISTANT - MACHINE LEARNING DEMONSTRATION")
    print("  Algorithm: DecisionTreeClassifier (Scikit-Learn)")
    print("=" * 65)

    # 1. Synthetic Educational Dataset
    feature_names = ["has_fever", "has_cough", "has_headache", "has_shivering"]

    label_names = {
        0: "Mild Tension/Fatigue Pattern",
        1: "Common Cold / Viral Respiratory Pattern",
        2: "Fever with Chills Pattern"
    }

    # Training Data (12 synthetic training examples)
    X_train = np.array([
        [0, 0, 1, 0],  # Mild tension
        [0, 0, 1, 0],
        [0, 0, 0, 0],
        [0, 1, 0, 0],  # Mild throat irritation
        [1, 1, 0, 0],  # Cold / respiratory
        [1, 1, 1, 0],
        [0, 1, 1, 0],
        [1, 1, 0, 0],
        [1, 0, 1, 1],  # Fever with chills
        [1, 0, 0, 1],
        [1, 1, 1, 1],
        [1, 0, 0, 1],
    ])

    y_train = np.array([
        0, 0, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2
    ])

    print("\n[Step 1] Initializing Synthetic Feature Set:")
    train_summary = pd.DataFrame(X_train, columns=feature_names)
    train_summary["Category"] = [label_names[y] for y in y_train]
    print(train_summary.head(6).to_string(index=False))

    # 2. Model Initialization and Training
    print("\n[Step 2] Training DecisionTreeClassifier...")
    clf = DecisionTreeClassifier(max_depth=3, random_state=42)
    clf.fit(X_train, y_train)
    print("-> Model training complete! Decision rules learned.")

    # 3. Model Evaluation on Test Cases
    X_test = np.array([
        [0, 0, 1, 0],  # Expected: Tension (0)
        [1, 1, 0, 0],  # Expected: Cold/Respiratory (1)
        [1, 0, 0, 1],  # Expected: Fever with Chills (2)
    ])
    y_test = np.array([0, 1, 2])

    predictions = clf.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"\n[Step 3] Evaluation on Test Examples:")
    for i, test_sample in enumerate(X_test):
        pred_label = label_names[predictions[i]]
        true_label = label_names[y_test[i]]
        print(f"  Test Case #{i+1}: Features={test_sample} -> Predicted: '{pred_label}' (Actual: '{true_label}')")

    print(f"\nTest Accuracy: {accuracy * 100:.1f}%")

    print("\n" + "=" * 65)
    print("NOTE FOR VIVA: Real clinical healthcare involves complex nuances,")
    print("patient history, and physical examination. Therefore, Rural Health Assistant")
    print("relies on safe educational guidance rather than autonomous diagnostic ML.")
    print("=" * 65)

if __name__ == "__main__":
    run_ml_demonstration()
