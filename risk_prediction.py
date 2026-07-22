import joblib

# Load trained model
model = joblib.load("models/risk_model.pkl")

def predict_risk(income, credit_score, loan_amount, emi, employment_years):
    data = [[income, credit_score, loan_amount, emi, employment_years]]

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0]

    risk = "High Risk" if prediction == 1 else "Low Risk"

    return {
        "Risk": risk,
        "Confidence": f"{max(probability)*100:.2f}%"
    }


if __name__ == "__main__":
    result = predict_risk(
        income=30000,
        credit_score=620,
        loan_amount=500000,
        emi=12000,
        employment_years=2
    )

    print(result)