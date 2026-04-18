# Superstore Sales Analysis & Management System

##  About This Project

This project was created as part of my learning journey in data analytics. I wanted to understand how real-world retail data works, so I built a complete system starting from data generation to dashboard visualization using Power BI.

Through this project, I explored how sales, inventory, and customer behavior are connected and how businesses can use this data for better decision-making.

---

## Overview

This project builds a complete data analysis pipeline — from synthetic data generation to extracting business insights and visualizing them through Power BI dashboards.

The dataset simulates a real-world superstore environment including sales, profit, customers, inventory, and delivery performance.

---

## Problem Statement

The goal of this project is to analyze sales and operational data to:

- Identify top-performing categories and regions  
- Understand customer behavior and segments  
- Analyze profit trends and margins  
- Monitor inventory and reorder requirements  
- Evaluate delivery performance  

---

## Tools & Technologies

- Python (Pandas, NumPy)  
- Matplotlib & Seaborn (Visualization)  
- Power BI (Dashboarding)  
- Faker (Synthetic Data Generation)  

---

## Project Structure

```
EDA_Sales_Project/
│
├── data/                     # Dataset (CSV)
├── notebooks/                # Jupyter Notebook & Python scripts
├── dashboard/                # Power BI (.pbix file)
├── images/                   # Dashboard screenshots
└── README.md
```


---

## Dataset Creation

A synthetic dataset of 1000 records was generated using Python and the Faker library.

Features include:

- Customer details (ID, segment, location)  
- Product information (category, pricing)  
- Sales metrics (quantity, sales, profit, discount)  
- Inventory (stock, reorder logic)  
- Delivery & payment details  

---

## Exploratory Data Analysis (EDA)

### ✔ Data Quality Checks

- Checked missing values  
- Identified duplicate records  
- Converted date columns into proper datetime format  

---

### Univariate Analysis

- Distribution of categories, regions, and payment modes  
- Frequency analysis of delivery status and customer segments  
- Statistical summary of numerical variables  

---

### Bivariate Analysis

- Sales, profit, and order count by category  
- Profit margin comparison across categories  

---

### Regional Analysis

- Sales and profit distribution across regions  
- Order volume and profitability comparison  

---

### Time Series Analysis

Monthly trends for:

- Sales  
- Profit  
- Order count  

---

### Correlation Analysis

- Relationship between sales, cost, and profit  
- Impact of discount on profitability  

---

### Customer Segment Analysis

- Total and average sales per segment  
- Profit contribution by segment  
- Discount patterns across segments  

---

## Key Insights

- The Furniture category contributes the highest overall profit, indicating strong demand and better margins compared to other categories.
- Certain regions outperform others in both sales and profitability  
- Profit margin varies significantly across categories  
- Customer segments show different buying and profitability patterns  
- Delivery performance highlights operational efficiency  

---

## Dashboard

Power BI dashboards were created to visualize:

### 🔹 Sales Overview
![Sales Dashboard](images/dashboard1.png)

### 🔹 Inventory & Supplier
![Inventory Dashboard](images/dashboard2.png)

### 🔹 Customer & Delivery
![Customer Dashboard](images/dashboard3.png)

---

## Conclusion

This project demonstrates end-to-end data analysis skills including:

- Data generation  
- Data cleaning  
- Statistical analysis  
- Data visualization  
- Business insight generation  

---

##  What I Learned

- How to generate realistic datasets using Python  
- Performing structured EDA for business insights  
- Building interactive dashboards in Power BI  
- Understanding relationships between sales, inventory, and customer behavior  

---