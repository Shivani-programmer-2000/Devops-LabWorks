import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier  # Change to classifier for classification tasks
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load dataset
data = pd.read_csv('heart_disease_dataset.csv')  # Update the dataset filename

# Print column names to debug
print("Columns in dataset:", data.columns)

# Optional: Strip whitespace from column names
data.columns = data.columns.str.strip()

# Data preprocessing (modify this based on your dataset)
# Example columns: 'age', 'cholesterol', 'blood_pressure', and 'heart_disease'
# Ensure these columns exist in your dataset
try:
    # Prepare feature and target variables
    X = data[['age','anaemia', 'creatinine_phosphokinase', 'diabetes',
       'ejection_fraction', 'high_blood_pressure']]  # Adjust features as needed
    y = data['DEATH_EVENT']  # Target variable for heart disease prediction
except KeyError as e:
    print(f"KeyError: {e}. Please check the column names in your dataset.")
    raise  # Raise the error after printing the message for debugging

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a RandomForest model
model = RandomForestClassifier(n_estimators=100, random_state=42)  # Change to RandomForestClassifier
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Save the model
joblib.dump(model, 'heart_disease_model.pkl')