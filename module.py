import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("data (1).csv")

# Drop unwanted columns safely
columns_to_drop = ['date', 'waterfront', 'view', 'condition', 'yr_built',
                   'yr_renovated', 'street', 'statezip']
df_filtered = df.drop(columns=[c for c in columns_to_drop if c in df.columns])

# Combine area features
df_combined_area = df_filtered.copy()
df_combined_area['total_area'] = df_combined_area['sqft_living'] + df_combined_area['sqft_lot']

# Drop original area columns if exist
columns_to_drop_area = ['sqft_living', 'sqft_lot', 'sqft_above', 'sqft_basement']
df_combined_area = df_combined_area.drop(columns=[c for c in columns_to_drop_area if c in df_combined_area.columns])

# Features & Target
X = df_combined_area[['total_area', 'bedrooms', 'bathrooms', 'city', 'country']]
y = df_combined_area['price']

# Convert categorical to numeric
X = pd.get_dummies(X, columns=['city', 'country'], drop_first=True)

# Handle missing values (if any)
X = X.fillna(0)
y = y.fillna(0)

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
with open("house_price_model.pkl", "wb") as file:
    pickle.dump(model, file)

# Save model columns for Flask inference
with open("model_columns.pkl", "wb") as f:
    pickle.dump(X.columns.tolist(), f)

print("Model trained and saved successfully")
