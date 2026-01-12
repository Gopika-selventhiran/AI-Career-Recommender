# src/predict_career.py
import joblib
import pandas as pd

# 1️⃣ Load the trained model
model = joblib.load('../models/career_model.pkl')

# 2️⃣ Take user input
print("✨ Welcome to AI Career Recommendation System ✨\n")
coding = int(input("Rate your interest in Coding (1-5): "))
design = int(input("Rate your interest in Design (1-5): "))
research = int(input("Rate your interest in Research (1-5): "))
logic = int(input("Rate your Logical Thinking (1-5): "))
communication = int(input("Rate your Communication Skills (1-5): "))

# 3️⃣ Put inputs into a DataFrame (like a mini table)
X_new = pd.DataFrame([[coding, design, research, logic, communication]],
                     columns=['coding', 'design', 'research', 'logic', 'communication'])

# 4️⃣ Make prediction
predicted_career = model.predict(X_new)[0]

# 5️⃣ Display output
print("\n🌟 Based on your interests, your recommended career is:", predicted_career, "🌟")
