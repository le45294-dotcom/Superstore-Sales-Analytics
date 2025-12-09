# ============================================================
#  SUPERSTORE SALES ANALYSIS - FULL PYTHON SCRIPT (FIXED)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.rcParams['figure.figsize'] = (12, 6)
sns.set_style("whitegrid")

# ------------------------------------------------------------
# 1. ĐỌC DỮ LIỆU
# ------------------------------------------------------------
# File Excel phải nằm cùng thư mục với file cleandata.py
# Nếu tên file khác, sửa lại cho đúng
df = pd.read_excel("Sample - Superstore.xlsx")

print("Dữ liệu ban đầu:")
print(df.head())
print("\nKiểu dữ liệu ban đầu:")
print(df.dtypes)

# ------------------------------------------------------------
# 2. LÀM SẠCH DỮ LIỆU
# ------------------------------------------------------------

# Xóa cột Unnamed (nếu có)
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Chuyển kiểu ngày tháng
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Ép kiểu các cột số về dạng numeric (phòng trường hợp bị string)
num_cols = ["Sales", "Profit", "Discount", "Quantity"]
for col in num_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

print("\nSau khi ép kiểu số:")
print(df[num_cols].dtypes)

# Loại bỏ dòng trùng lặp
df = df.drop_duplicates()

# Loại các dòng mà Sales hoặc Profit bị thiếu (NaN)
df = df.dropna(subset=["Sales", "Profit"])

# Loại thêm dòng Sales = 0 để tránh chia 0
df = df[df["Sales"] != 0]

# Tạo các cột thời gian
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Day"] = df["Order Date"].dt.day

# Tạo cột số ngày giao hàng
df["Ship_Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

# Tạo cột biên lợi nhuận (Profit Margin)
df["Profit_Margin"] = df["Profit"] / df["Sales"]

print("\nThông tin dữ liệu sau khi làm sạch:")
print(df.info())

# ------------------------------------------------------------
# 3. PHÂN TÍCH DỮ LIỆU (EDA)
# ------------------------------------------------------------

# --- 3.1 Sales theo năm ---
sales_by_year = df.groupby("Order Year")[["Sales", "Profit"]].sum().reset_index()
print("\nSales theo năm:")
print(sales_by_year)

plt.plot(sales_by_year["Order Year"], sales_by_year["Sales"], marker='o')
plt.title("Sales theo năm")
plt.xlabel("Năm")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# --- 3.2 Phân tích theo Category ---
cat_perf = df.groupby("Category")[["Sales", "Profit"]].sum().reset_index()
print("\nHiệu quả theo Category:")
print(cat_perf)

sns.barplot(data=cat_perf, x="Category", y="Sales")
plt.title("Sales theo Category")
plt.show()

sns.barplot(data=cat_perf, x="Category", y="Profit")
plt.title("Profit theo Category")
plt.show()

# --- 3.3 Phân tích theo Sub-Category ---
subcat_perf = df.groupby("Sub-Category")[["Sales", "Profit"]].sum().reset_index()
subcat_perf = subcat_perf.sort_values("Sales", ascending=False)

print("\nTop Sub-Category theo Sales:")
print(subcat_perf.head())

plt.xticks(rotation=90)
sns.barplot(data=subcat_perf, x="Sub-Category", y="Profit")
plt.title("Profit theo Sub-Category")
plt.show()

# --- 3.4 Phân tích theo Segment ---
segment_perf = df.groupby("Segment")[["Sales", "Profit"]].sum().reset_index()
print("\nHiệu quả theo Segment:")
print(segment_perf)

sns.barplot(data=segment_perf, x="Segment", y="Profit")
plt.title("Profit theo Segment")
plt.show()

# --- 3.5 Phân tích theo Region ---
region_perf = df.groupby("Region")[["Sales", "Profit"]].sum().reset_index()
print("\nHiệu quả theo Region:")
print(region_perf)

sns.barplot(data=region_perf, x="Region", y="Sales")
plt.title("Sales theo Region")
plt.show()

# --- 3.6 Phân tích thời gian giao hàng ---
plt.hist(df["Ship_Days"], bins=20, edgecolor="black")
plt.title("Phân bố số ngày giao hàng")
plt.xlabel("Số ngày giao")
plt.ylabel("Tần suất")
plt.show()

# ------------------------------------------------------------
# 4. XUẤT DỮ LIỆU CHO POWER BI
# ------------------------------------------------------------

df.to_csv("superstore_clean.csv", index=False)
print("\n-----------------------------------------")
print("Đã xuất file superstore_clean.csv thành công!")
print("Đường dẫn: C:/Users/Admin/Downloads/Sale/superstore_clean.csv")
print("-----------------------------------------")
