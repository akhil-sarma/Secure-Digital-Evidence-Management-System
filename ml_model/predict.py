import joblib

# Load the trained model
model = joblib.load("ml_model/model.pkl")

def predict(features):
    prediction = model.predict([features])
    return prediction[0]