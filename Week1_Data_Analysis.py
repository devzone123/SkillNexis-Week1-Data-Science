#!/usr/bin/env python
# coding: utf-8

# In[2]:


get_ipython().system('pip install pandas numpy matplotlib seaborn openpyxl')


# In[5]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel(r"C:\Users\hp\Documents\Week1_Data_Cleaning.xlsx")

print(df.head())


# In[7]:


df.info()


# In[ ]:


df=p


# In[6]:


# Total Rows and Columns
print("Dataset Shape:", df.shape)

# Column Names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset Information
print("\nDataset Information:")
df.info()

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())


# In[8]:


# Check Duplicate Rows
print("Total Duplicate Rows:", df.duplicated().sum())


# In[9]:


df = df.drop_duplicates()

print("Rows and Columns after removing duplicates:", df.shape)


# In[10]:


print(df.isnull().sum())


# In[11]:


df["Postal Code"] = df["Postal Code"].fillna("Not Available")


# In[12]:


display(df.head(10))


# In[13]:


df.to_excel(
    r"C:\Users\hp\Documents\Week1_Cleaned_Data.xlsx",
    index=False
)


# In[14]:


# Check Missing Values
print("Missing Values in Each Column:")
print(df.isnull().sum())

# Total Missing Values
print("\nTotal Missing Values:", df.isnull().sum().sum())


# In[15]:


df["Postal Code"] = df["Postal Code"].fillna("Not Available")


# In[16]:


print("Missing Values After Cleaning:")
print(df.isnull().sum())


# In[17]:


# Check DataFrame Structure

print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()


# In[18]:


# Statistical Summary
df.describe()


# In[19]:


df.to_excel(
    r"C:\Users\hp\Documents\Week1_Cleaned_Data.xlsx",
    index=False
)

print("Cleaned Dataset Saved Successfully!")


# In[20]:


region_sales = df.pivot_table(
    values="Sales",
    index="Region",
    aggfunc="sum"
)

display(region_sales)


# In[21]:


region_sales = df.pivot_table(
    values="Sales",
    index="Region",
    aggfunc="sum"
)

region_sales["Sales"] = region_sales["Sales"].round(2)

display(region_sales)


# In[22]:


import matplotlib.pyplot as plt

region_sales.plot(
    kind="bar",
    figsize=(14, 6),
    legend=False
)

plt.title("Region-wise Total Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=75)
plt.tight_layout()
plt.show()


# In[23]:


print("Mean Sales:", df["Sales"].mean())

print("Median Sales:", df["Sales"].median())

print("Mode Sales:", df["Sales"].mode()[0])


# In[24]:


# Find Top 10 Sales

top_10_sales = df.nlargest(10, "Sales")

display(top_10_sales)


# In[25]:


plt.figure(figsize=(10, 5))

plt.bar(
    top_10_sales["Product Name"],
    top_10_sales["Sales"]
)

plt.title("Top 10 Sales")
plt.xlabel("Product Name")
plt.ylabel("Sales")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()


# In[26]:


plt.figure(figsize=(12, 7))

plt.barh(
    top_10_sales["Product Name"],
    top_10_sales["Sales"]
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()


# In[27]:


category_sales = df.groupby("Category")["Sales"].sum()

print(category_sales)


# In[28]:


plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Total Revenue")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# In[29]:


# Total Revenue
total_revenue = df["Sales"].sum()

print("Total Revenue:", round(total_revenue, 2))


# In[30]:


# Convert Order Date into DateTime
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Extract Year
df["Year"] = df["Order Date"].dt.year

# Calculate Yearly Sales
yearly_sales = df.groupby("Year")["Sales"].sum()

print(yearly_sales)


# In[31]:


# Segment-wise Revenue

segment_sales = df.groupby("Segment")["Sales"].sum()

print("Segment-wise Revenue:")
print(segment_sales)


# In[32]:


plt.figure(figsize=(8, 5))

segment_sales.plot(kind="bar")

plt.title("Segment-wise Revenue")
plt.xlabel("Segment")
plt.ylabel("Total Revenue")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# In[33]:


import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# 1. Category-wise Sales
category_sales.plot(kind="bar", ax=axes[0, 0])
axes[0, 0].set_title("Sales by Category")
axes[0, 0].set_ylabel("Revenue")

# 2. Yearly Sales Trends
yearly_sales.plot(kind="line", marker="o", ax=axes[0, 1])
axes[0, 1].set_title("Yearly Sales Trends")
axes[0, 1].set_ylabel("Revenue")

# 3. Segment-wise Revenue
segment_sales.plot(kind="bar", ax=axes[1, 0])
axes[1, 0].set_title("Segment-wise Revenue")
axes[1, 0].set_ylabel("Revenue")

# 4. Total Revenue
axes[1, 1].text(
    0.5, 0.5,
    f"Total Revenue\n{total_revenue:,.2f}",
    ha="center",
    va="center",
    fontsize=20
)
axes[1, 1].set_title("Overall Sales")
axes[1, 1].axis("off")

plt.suptitle("Sales Performance Dashboard", fontsize=18)
plt.tight_layout()
plt.show()


# In[34]:


segment_sales = df.groupby("Segment")["Sales"].sum()

print("Segment-wise Revenue:")
print(segment_sales)


# In[35]:


plt.figure(figsize=(8, 5))

segment_sales.plot(kind="bar")

plt.title("Segment-wise Revenue")
plt.xlabel("Segment")
plt.ylabel("Total Revenue")

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# In[36]:


fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# 1. Sales by Category
category_sales.plot(kind="bar", ax=axes[0, 0])
axes[0, 0].set_title("Sales by Category")
axes[0, 0].set_ylabel("Revenue")

# 2. Yearly Sales Trends
yearly_sales.plot(kind="line", marker="o", ax=axes[0, 1])
axes[0, 1].set_title("Yearly Sales Trends")
axes[0, 1].set_ylabel("Revenue")

# 3. Segment-wise Revenue
segment_sales.plot(kind="bar", ax=axes[1, 0])
axes[1, 0].set_title("Segment-wise Revenue")
axes[1, 0].set_ylabel("Revenue")

# 4. Total Revenue
axes[1, 1].text(
    0.5, 0.5,
    f"Total Revenue\n{total_revenue:,.2f}",
    ha="center",
    va="center",
    fontsize=20
)
axes[1, 1].set_title("Overall Sales")
axes[1, 1].axis("off")

plt.suptitle("Sales Performance Dashboard", fontsize=18)
plt.tight_layout()
plt.show()


# In[37]:


df.to_excel(
    r"C:\Users\hp\Documents\Week1_Cleaned_Data.xlsx",
    index=False
)

print("Dataset Saved Successfully!")


# In[ ]:




