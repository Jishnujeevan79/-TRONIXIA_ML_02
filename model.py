import pandas as pd
from sklearn.ensemble import RandomForestRegressor

df = pd.read_csv("house_data.csv")

X = df[['area', 'bedrooms', 'bathrooms']]
y = df['price']

model = RandomForestRegressor()
model.fit(X, y)

def predict_price(area, bedrooms, bathrooms):
    prediction = model.predict([[area, bedrooms, bathrooms]])
    return int(prediction[0])