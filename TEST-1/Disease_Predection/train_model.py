import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib

# Load dataset
data = pd.read_csv('HEALTH_RECORDS.csv')  # Update the dataset filename

# Print column names to debug
print("Columns in dataset:", data.columns)

# Optional: Strip whitespace from column names
data.columns = data.columns.str.strip()

# Data preprocessing (modify this based on your dataset)
# Convert categorical variables into numeric form using one-hot encoding or label encoding
data = pd.get_dummies(data, columns=['GENDER', 'SYMPTOMS', 'TABLET_PRESCIBED'], drop_first=True)

# Adjust features and target variables based on your available columns
try:
    X = data[['AGE', 'DOSAGE']]  # Example features
    Y = data['DURATION']  # Target variable (adjust based on your prediction goal)
except KeyError as e:
    print(f"KeyError: {e}. Please check the column names in your dataset.")
    raise  # Raise the error after printing the message for debugging

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

# Train a RandomForest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("Classification Report:\n", classification_report(y_test, y_pred))

# Save the model
joblib.dump(model, 'disease_modeL.pkl')
