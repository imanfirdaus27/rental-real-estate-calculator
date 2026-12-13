"""
Rental Real Estate Calculator
=============================
MAXD 5213 Special Topics in Applied Data Science - Streamlit Lab Exercise 1

A simple interactive Streamlit dashboard that helps a landlord estimate the
mortgage, rental yield and yearly profit of a rental property.

Inputs (sidebar sliders):
    1. House Price       - value of the real estate
    2. Monthly Rent      - rent charged each month
    3. Down Payment      - amount paid upfront to the bank
    4. Loan Term (years) - how many years the bank finances the loan
    5. Annual Interest   - yearly interest rate charged by the bank (%)
    6. Monthly Taxes     - taxes paid monthly to the local authority

Outputs (main page):
    House Price, Down Payment (%), Principle (%), Monthly Mortgage,
    Monthly Rent-to-Value, Annual Gross Rental and Annual Profit.

Author : Muhammad Iman Firdaus bin Md Rostan (M152510008)
Run    : streamlit run rental_calculator.py
"""

import streamlit as st


# ---------------------------------------------------------------------------
# Calculation functions
# ---------------------------------------------------------------------------
def monthly_mortgage(principle: float, annual_interest: float, years: int) -> float:
    """Return the monthly mortgage payment.

    Steps follow the lab notes (Zacks formula):
        1. monthly rate = annual interest / 12
        2. add 1 to the monthly rate
        3. number of payments = years x 12
        4. raise (1 + monthly rate) to the power of -(number of payments)
        5. subtract that result from 1
        6. divide the monthly rate by the result
        7. multiply by the loan amount (principle)

    Args:
        principle: amount borrowed from the bank.
        annual_interest: annual interest rate in percent (e.g. 5.0 for 5%).
        years: loan term in years.
    """
    monthly_rate = (annual_interest / 100) / 12          # step 1
    n_payments = years * 12                               # step 3

    # If the interest is 0%, there is no interest: just split the loan equally.
    if monthly_rate == 0:
        return principle / n_payments

    factor = (1 + monthly_rate) ** (-n_payments)          # steps 2 and 4
    return (monthly_rate / (1 - factor)) * principle      # steps 5, 6 and 7


def calculate(house_price, monthly_rent, down_payment, years, annual_interest, monthly_taxes):
    """Compute every output shown on the dashboard and return them in a dict."""
    principle = house_price - down_payment
    mortgage = monthly_mortgage(principle, annual_interest, years)
    annual_gross = monthly_rent * 12
    return {
        "down_pct": down_payment / house_price * 100,
        "principle": principle,
        "principle_pct": principle / house_price * 100,
        "mortgage": mortgage,
        "rent_to_value": monthly_rent / house_price * 100,
        "annual_gross": annual_gross,
        "annual_profit": annual_gross - (mortgage + monthly_taxes) * 12,
    }


# ---------------------------------------------------------------------------
# Page layout
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Rental Real Estate Calculator", page_icon="🏠")

# Sidebar: all six inputs as sliders (ranges and defaults follow Figure 1)
st.sidebar.header("Inputs")
house_price = st.sidebar.slider("House Price", 200_000, 2_000_000, 500_000, step=10_000)
monthly_rent = st.sidebar.slider("Monthly Rent", 1_000, 10_000, 3_000, step=100)
down_payment = st.sidebar.slider("Down Payment", 40_000, 400_000, 100_000, step=5_000)
loan_years = st.sidebar.slider("Loan Term in Years", 1, 30, 30)
annual_interest = st.sidebar.slider("Annual Interest", 0.00, 10.00, 5.00, step=0.05, format="%.2f")
monthly_taxes = st.sidebar.slider("Monthly Taxes", 0, 1_000, 250, step=10)

# Calculate all outputs from the current slider values
r = calculate(house_price, monthly_rent, down_payment, loan_years, annual_interest, monthly_taxes)

# Main page: title and results
st.title("Rental Real Estate Calculator")

st.write(f"**House Price:** ${house_price:,.0f}")
st.write(f"**Down Payment ({r['down_pct']:.0f}%):** ${down_payment:,.0f}")
st.write(f"**Principle:** ${r['principle']:,.0f} ({r['principle_pct']:.1f}%)")
st.write(f"**Monthly Mortgage:** ${r['mortgage']:,.0f}")
st.write(f"**Monthly Rent-To-Value:** {r['rent_to_value']:.2f}%")
st.write(f"**Annual Gross Rental:** ${r['annual_gross']:,.0f}")

# Show profit in green if positive, red if it is a loss
profit = r["annual_profit"]
colour = "green" if profit >= 0 else "red"
st.markdown(f"**Annual Profit:** :{colour}[${profit:,.0f}]")

st.caption("Move the sliders in the sidebar to update the results instantly.")
