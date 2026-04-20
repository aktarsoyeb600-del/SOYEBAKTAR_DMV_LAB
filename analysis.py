import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv("company.csv")

# -------------------------
# CLEAN REVIEWS
# -------------------------
def convert_reviews(val):
    if pd.isna(val):
        return np.nan
    
    val = str(val).lower()
    
    # remove words and symbols
    val = val.replace("reviews", "").replace("review", "")
    val = val.replace("(", "").replace(")", "").strip()
    
    if "k" in val:
        return float(val.replace("k", "").strip()) * 1000
    elif "m" in val:
        return float(val.replace("m", "").strip()) * 1000000
    else:
        return float(val.strip())

df['review_num'] = df['review_count'].apply(convert_reviews)

# -------------------------
# CLEAN YEARS
# -------------------------
df['years_clean'] = df['years'].str.extract(r'(\d+)')
df['years_clean'] = pd.to_numeric(df['years_clean'], errors='coerce')

# -------------------------
# EMPLOYEE CATEGORY
# -------------------------
def categorize(emp):
    emp = str(emp)
    
    if "1 Lakh+" in emp:
        return "Large"
    elif "50k" in emp:
        return "Medium"
    elif "10k" in emp:
        return "Small"
    else:
        return "Small"

df['emp_category'] = df['employees'].apply(categorize)

# -------------------------
# 1. PIE CHART (EMPLOYEES)
# -------------------------
emp_counts = df['emp_category'].value_counts()

plt.figure()
plt.pie(emp_counts, labels=emp_counts.index, autopct='%1.1f%%')
plt.title("Employees Distribution")
plt.savefig("pie_chart.png")
plt.show()

# -------------------------
# 2. FUNNEL CHART (REVIEWS)
# -------------------------
df_sorted = df.sort_values(by='review_num', ascending=False)

plt.figure(figsize=(8,6))
plt.barh(df_sorted['name'], df_sorted['review_num'])
plt.xlabel("Number of Reviews")
plt.title("Company Reviews Funnel")
plt.gca().invert_yaxis()
plt.savefig("funnel_chart.png")
plt.show()

# -------------------------
# 3. BAR CHART (RATINGS)
# -------------------------
df_ratings = df.sort_values(by='ratings', ascending=False)

plt.figure(figsize=(10,5))
plt.bar(df_ratings['name'], df_ratings['ratings'])
plt.xticks(rotation=90)
plt.title("Company Ratings")
plt.ylabel("Ratings")
plt.savefig("bar_chart.png")
plt.show()

# -------------------------
# 4. LINE CHART (YEARS)
# -------------------------
plt.figure(figsize=(10,5))
plt.plot(df['name'], df['years_clean'], marker='o')
plt.xticks(rotation=90)
plt.title("Company Years")
plt.ylabel("Years")
plt.savefig("line_chart.png")
plt.show()

# -------------------------
# 5. HQ TABLE
# -------------------------
print("\nCompany Headquarters:\n")
print(df[['name', 'hq']].to_string(index=False))