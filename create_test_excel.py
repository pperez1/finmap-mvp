import pandas as pd

data = {
    "Net Earnings (USD thousands)": [1200, 1300, 1250],
    "Total Cash Operating Outflows": [800, 820, 790],
    "Debt Coverage Ratio (Adj.)": [1.4, 1.5, 1.45],
    "FY24 Revenue Adjusted": [5000, 5200, 5100],
    "Opex - Facilities + Admin": [300, 310, 305],
    "Interest + Principal Coverage": [1.6, 1.55, 1.58]
}

df = pd.DataFrame(data)

df.to_excel("ai_required_test.xlsx", index=False)

print("Excel file created: ai_required_test.xlsx")