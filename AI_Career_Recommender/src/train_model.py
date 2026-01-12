# src/train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import joblib

# 1️⃣ Load dataset
df = pd.read_csv('../data/career_data.csv')

# 2️⃣ Split into features (X) and label (y)
X = df[['coding', 'design', 'research', 'logic', 'communication']]
y = df['career']

# 3️⃣ Split into training and testing data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4️⃣ Create the Decision Tree model
model = DecisionTreeClassifier(random_state=42)

# 5️⃣ Train the model
model.fit(X_train, y_train)

# 6️⃣ Predict using test data
y_pred = model.predict(X_test)

# 7️⃣ Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model trained successfully!")
print("Accuracy:", accuracy)

# 8️⃣ Save the trained model
joblib.dump(model, '../models/career_model.pkl')
print("Model saved as career_model.pkl")
