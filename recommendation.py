import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def explain_prediction(income, credit_score, loan_amount, emi, employment_years, risk):

    prompt = f"""
You are an AI banking assistant for IDBI Bank.

A loan application has been classified as:

Risk Level: {risk}

Customer Details:
- Income: ₹{income}
- Credit Score: {credit_score}
- Loan Amount: ₹{loan_amount}
- EMI: ₹{emi}
- Employment Years: {employment_years}

Provide:

1. Why this customer received this risk level.
2. Three recommendations for the bank officer.
3. Keep the explanation concise and professional.
"""

    response = model.generate_content(prompt)
    return response.text


if __name__ == "__main__":

    explanation = explain_prediction(
        income=30000,
        credit_score=620,
        loan_amount=500000,
        emi=12000,
        employment_years=2,
        risk="High Risk"
    )

    print(explanation)