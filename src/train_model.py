
import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

def train():
    df = pd.read_csv("../data/crop_data.csv")
    X = df.drop("label", axis=1)
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    models = {
        "Decision Tree": DecisionTreeClassifier(),
        "Random Forest": RandomForestClassifier(),
        "SVM": SVC(probability=True)
    }

    results = {}
    best_model = None
    best_accuracy = 0

    for name, model in models.items():
        model.fit(X_train, y_train)
        acc = accuracy_score(y_test, model.predict(X_test))
        results[name] = acc

        if acc > best_accuracy:
            best_accuracy = acc
            best_model = model

    os.makedirs("../model", exist_ok=True)
    joblib.dump(best_model, "../model/crop_model.pkl")
    joblib.dump(results, "../model/model_results.pkl")

    print("Training complete. Best Accuracy:", best_accuracy)

if __name__ == "__main__":
    train()
