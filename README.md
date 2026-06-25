# ⚡ EcoShift-2026: EV Adoption Predictor

![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge&logo=streamlit)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

---

## 📌 Project Overview

**EcoShift-2026** is an AI-powered EV Adoption Prediction System built as an MNC Standard AI Project for Future Mobility Analytics. It predicts the likelihood of a person switching to an Electric Vehicle based on financial, psychological, and geographical factors using a Random Forest ML Model.

> Built to simulate a production-grade Machine Learning system used by automotive and mobility companies in 2026.

---

## 🚀 Key Features

| Feature | Description |
|---|---|
| ⚡ **EV Adoption Prediction** | Predicts HIGH / LOW likelihood of EV adoption |
| 💰 **Financial Analysis** | Annual income & monthly fuel expense analysis |
| 🧠 **Readiness Score** | Custom formula combining awareness & knowledge scores |
| 🌍 **City Type Analysis** | Urban, Suburban, Rural based predictions |
| 📊 **Business SQL Queries** | MNC standard SQL logic for business insights |
| 🎯 **Interactive Dashboard** | Real-time Streamlit UI with sliders & inputs |

---

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| **Python 3.10** | Core language |
| **Streamlit** | Interactive dashboard & UI |
| **Pandas** | Data manipulation |
| **NumPy** | Numerical computing |
| **Scikit-Learn** | Random Forest ML Model |
| **Matplotlib / Seaborn** | Data visualization |
| **Pickle** | Model serialization |

---

## 🤖 Machine Learning Model

| Detail | Value |
|---|---|
| **Model** | Random Forest Classifier |
| **Task** | EV Adoption Likelihood Prediction |
| **Train/Test Split** | 80% / 20% |
| **Features Used** | Income, Fuel Expense, Awareness, Knowledge, Range Anxiety, City Type |
| **Model File** | `ev_model.pkl` |

---

## 📊 Readiness Score Formula

```
Readiness Score = (Environmental Awareness + EV Knowledge) / (Range Anxiety + 1)

If Readiness > 1.2 AND Income > $25,000 → HIGH Likelihood
Else → LOW Likelihood
```

---

## 📁 Project Structure

```
EcoShift-2026-EV-Adoption-Predictor/
│
├── app.py                  # Streamlit dashboard (main UI)
├── main.py                 # ML model training & EDA
├── ev_model.pkl            # Trained Random Forest model
├── Figure_1.png            # Income vs Savings scatter plot
├── Figure_2.png            # Correlation heatmap
├── Figure_3.png            # Feature importance chart
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/Sufiyankhokhar/EcoShift-2026-EV-Adoption-Predictor.git

# 2. Navigate to project folder
cd EcoShift-2026-EV-Adoption-Predictor

# 3. Install dependencies
pip install streamlit pandas numpy scikit-learn matplotlib seaborn

# 4. Run the dashboard
streamlit run app.py
```

---

## 📸 Dashboard Preview

### ⚡ EV Adoption Predictor UI
![EcoShift Dashboard](Figure_1.png)

### 📊 Feature Importance
![Feature Importance](Figure_3.png)

---

## 💼 Business SQL Query (MNC Standard)

```sql
SELECT city_type, AVG(monthly_savings)
FROM EV_Table
GROUP BY city_type;
```

---

## 👨‍💻 Author

**Sufiyan Khokhar**
- 🐙 GitHub: [@Sufiyankhokhar](https://github.com/Sufiyankhokhar)
- 📧 Email: sufiyankhokhar2003@gmail.com

---

## ⭐ Support

Agar ye project helpful laga toh **Star ⭐** zaroor karo!

---

*Built with ❤️ using Python, Scikit-Learn, Streamlit and Machine Learning*
