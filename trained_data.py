import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("Diabets_data.csv")
data.columns = data.columns.str.strip()

print("Coulumns in dataset",data.columns)
if "Outcome" not in data.columns:
    raise ValueError("Outcome column not found.Check CSV header.")

# Features and target
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Choose algorithm
algorithm = "logistic"   # change to "tree" if needed

if algorithm == "logistic":
    model = LogisticRegression(max_iter=1000)
else:
    model = DecisionTreeClassifier()

# Train
model.fit(X_train, y_train)

# Accuracy
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

# Save model
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save accuracy
with open("accuracy.txt", "w") as f:
    f.write(str(round(accuracy, 3)))

print("Model Saved Successfully")
