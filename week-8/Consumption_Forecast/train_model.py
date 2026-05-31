import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib

# Load dataset
data = pd.read_csv('energy_dataset.csv')  # Update the dataset filename if needed

# Print column names to debug
print("Columns in dataset:", data.columns)

# Optional: Strip whitespace from column names
data.columns = data.columns.str.strip()

# Data preprocessing
# Convert 'time' column to datetime and remove time zone information
data['time'] = pd.to_datetime(data['time'], errors='coerce', utc=True).dt.tz_convert(None)

# Extract useful time features
data['year'] = data['time'].dt.year
data['month'] = data['time'].dt.month
data['day'] = data['time'].dt.day
data['hour'] = data['time'].dt.hour

# Dropping rows where 'total load actual' or 'time' has missing values (NaN)
data = data.dropna(subset=['total load actual', 'time'])

# Selecting relevant features for consumption forecasting
try:
    X = data[['year', 'month', 'day', 'hour', 'generation fossil gas', 
              'generation wind onshore', 'generation solar', 'price day ahead']]  # Adjust features based on your dataset
    y = data['total load actual']  # Target variable (actual consumption)
except KeyError as e:
    print(f"KeyError: {e}. Please check the column names in your dataset.")
    raise  # Raise the error after printing the message for debugging

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a RandomForest model for consumption forecasting (regression)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
print(f"Mean Squared Error: {mean_squared_error(y_test, y_pred)}")

# Save the model
joblib.dump(model, 'consumption_forecasting_model.pkl')