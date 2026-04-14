import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report


# 1. Paths

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MODEL_DIR = os.path.join(BASE_DIR, "ml")

DATA_PATH = os.path.join(DATA_DIR, "stress_cleaned.csv")
MODEL_PATH = os.path.join(MODEL_DIR, "stress_model.pkl")

# 2. Load cleaned dataset

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully")
print(df.head())


# 3. Split features & target

X = df.drop(columns=['StressLevel'])
y = df['StressLevel']

# 4. Train-test split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# 5. Train Decision Tree

model = DecisionTreeClassifier(
    criterion='gini',
    max_depth=5,
    random_state=42
)

model.fit(X_train, y_train)


# 6. Evaluate model

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("\nModel Accuracy:", accuracy)
print("\nClassification Report:\n", classification_report(y_test, y_pred))


# 7. Save model

joblib.dump(model, MODEL_PATH)

print("\n Model trained and saved successfully!")
print("Model path:", MODEL_PATH)
