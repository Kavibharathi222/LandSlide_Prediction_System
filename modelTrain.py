from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
df = pd.read_csv(r"Dataset Path")

# Features & target
X = df[["Rainfall (mm)", "Soil Moisture (%)", "Temperature (°C)", "Humidity (%)", "Seismic Activity (Richter)"]]
y = df["Landslide (Yes/No)"].map({"Yes": 1, "No": 0})  


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)


y_pred = rf_model.predict(X_test)
print(f"✅ Model Accuracy: {accuracy_score(y_test, y_pred):.2f}")


print("\n🔍 Classification Report:")
print(classification_report(y_test, y_pred))

# Save the model
joblib.dump(rf_model, 'landslide_model1.pkl')


def plot_train_test_accuracy():
    train_accuracies = []
    test_accuracies = []
    n_estimators_range = np.arange(10, 210, 10)  # Test different numbers of trees

    for n in n_estimators_range:
        rf = RandomForestClassifier(n_estimators=n, random_state=42)
        rf.fit(X_train, y_train)

        # Accuracy scores
        train_acc = accuracy_score(y_train, rf.predict(X_train))
        test_acc = accuracy_score(y_test, rf.predict(X_test))

        train_accuracies.append(train_acc)
        test_accuracies.append(test_acc)

    # Plot the results
    plt.figure(figsize=(10, 5))
    plt.plot(n_estimators_range, train_accuracies, label="Training Accuracy", marker='o')
    plt.plot(n_estimators_range, test_accuracies, label="Testing Accuracy", marker='s', linestyle='dashed')

    plt.xlabel("Number of Trees in Random Forest")
    plt.ylabel("Accuracy")
    plt.title("Training vs Testing Accuracy")
    plt.legend()
    plt.grid(True)
    plt.show()


plot_train_test_accuracy()
