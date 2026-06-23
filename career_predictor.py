import joblib

# Load trained model
model = joblib.load("models/career_model.pkl")

def predict_career(skills_text):
    skills_text = skills_text.lower()
    result = model.predict([skills_text])
    return result[0]

if __name__ == "__main__":
    skills = input("Enter your skills: ")
    print("Predicted Career:", predict_career(skills))