import pandas as pd

data = {
    "Operating Performance (Cash Basis)": [1200, 1100, 1150],
    "Total Fixed + Variable Expenditures": [700, 720, 690],
    "Debt Service Coverage (Normalized)": [1.35, 1.4, 1.38],
    "Gross Top-Line Earnings (FY2024)": [5000, 5200, 5100],
    "Administrative & Facility Burn Rate": [300, 310, 305],
    "Interest + Principal Obligations Covered": [1.6, 1.55, 1.58]
}

df = pd.DataFrame(data)
df.to_excel("ai_only_test.xlsx", index=False)

print("Created: ai_only_test.xlsx")