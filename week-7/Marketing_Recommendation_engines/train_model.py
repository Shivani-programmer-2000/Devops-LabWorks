import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
data = pd.read_csv('Marketing_Recommendation_Data.csv')  # Update the dataset filename

# Print column names to debug
print("Columns in dataset:", data.columns)

# Optional: Strip whitespace from column names
data.columns = data.columns.str.strip()

# Data preprocessing
# Assuming the dataset contains columns: 'categoryid', 'parentid', and 'interaction'
try:
    X = data[['categoryid']]  # Corrected column names
    y = data['parentid']  # Target variable (e.g., 1 for interaction, 0 for no interaction)
except KeyError as e:
    print(f"KeyError: {e}. Please check the column names in your dataset.")
    raise  # Raise the error after printing the message for debugging

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a RandomForest model for recommendations (binary classification)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")

# Save the model
joblib.dump(model, 'marketing_recommendation_model.pkl')
