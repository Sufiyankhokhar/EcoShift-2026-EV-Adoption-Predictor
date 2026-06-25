import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# DATA LOADING
path = r'C:\Users\Lenovo\Downloads\archive (2)\global_ev_adoption_behavior_2026.csv'
df = pd.read_csv(path)
print(" Dataset Loaded Successfully!")

# PROFESSIONAL DATA CLEANING
print(" Cleaning and Optimizing Data...")

# 'annual_income' missing values to fill in the cities accordings.
df['annual_income'] = df['annual_income'].fillna(df.groupby('city_type')['annual_income'].transform('median'))

# Categorical columns to change in Numbers (Label Encoding)
le = LabelEncoder()
categorical_cols = ['education_level', 'city_type', 'current_vehicle_type', 'ev_adoption_likelihood']

for col in categorical_cols:
    df[col] = le.fit_transform(df[col])

print(" Data Cleaning & Encoding Done!")

#  ADVANCED BUSINESS LOGIC (FEATURE ENGINEERING)
print(" Building 2026 Business Logic Features...")

# Logic 1: Monthly Savings (Switching to EV benefit)
df['monthly_savings'] = df['fuel_expense_per_month'] - df['monthly_charging_cost']

# Logic 2: Readiness Score (Mental + Financial Preparedness)
df['readiness_score'] = (df['environmental_awareness_score'] + df['ev_knowledge_score']) / (df['range_anxiety_score'] + 1)

print(" Logic Features Created!")

# VISUALIZATION (DATA INSIGHTS)
print(" Generating Visual Insights...")

# Insight 1: Savings vs Income Scatter
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='annual_income', y='monthly_savings', hue='ev_adoption_likelihood', palette='viridis')
plt.title('Income vs Savings Potential (EV Adoption Insight)')
plt.show()

# Insight 2: Correlation Heatmap (Sirf numeric columns ke liye)
plt.figure(figsize=(12, 8))
numeric_df = df.select_dtypes(include=[np.number]) # MNC standard: select numeric only for corr
sns.heatmap(numeric_df.corr(), annot=False, cmap='coolwarm')
plt.title('Feature Correlation Heatmap')
plt.show()

# MACHINE LEARNING MODEL (RANDOM FOREST)
print(" Training Machine Learning Model...")

# Features (X) and Target (y) to different
X = df.drop(['ev_adoption_likelihood'], axis=1) 
y = df['ev_adoption_likelihood']

# Data change in Train and Test(80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Random Forest Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Accuracy Check
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"\n Model Accuracy: {acc*100:.2f}%")
print("\n Detailed Report:\n", classification_report(y_test, y_pred))

# FEATURE IMPORTANCE (MNC EXPLAINABILITY)
print(" Identifying Key Drivers of EV Adoption...")
importances = pd.Series(model.feature_importances_, index=X.columns)
plt.figure(figsize=(10, 6))
importances.nlargest(7).plot(kind='barh', color='teal')
plt.title('Top 7 Factors Driving EV Adoption in 2026')
plt.show()

print("\n Project Execution Successful! ")
import pickle

#'ev_model.pkl' to save the model. 
with open('ev_model.pkl', 'wb') as file:
    pickle.dump(model, file)

print(" Model saved as ev_model.pkl")
