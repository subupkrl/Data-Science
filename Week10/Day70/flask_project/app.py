import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression
import joblib

# Load dataset
data = pd.read_csv("final_data.csv")

# ✅ Features
X = data[['house_age', 'total_rooms_area', 'households', 'income']]

# ✅ Correct target column
y = data['house_value']

# Scale
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

# Train model
model = LinearRegression()
model.fit(X_scaled, y)

# Save files
joblib.dump(model, "house_price_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Model saved successfully!")