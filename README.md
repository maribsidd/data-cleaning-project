# 📊 Data Cleaning & Visualization Project

> **Internship Task** | Due: 08 Jun 2026  
> Skills Demonstrated: Data Preprocessing · Pandas · Matplotlib · Seaborn · Data Storytelling

---

## 📌 Project Overview

This project works with a raw employee dataset containing **missing values**, **outliers**, and **duplicate records**. The pipeline cleans the data step-by-step and then generates **6 insightful visualizations** to uncover patterns and tell a story with data.

---

## 🗂️ Project Structure

```
data_cleaning_project/
│
├── data/
│   └── raw_data.csv          # Raw dataset (40 rows, 10 columns)
│
├── scripts/
│   ├── data_cleaning.py      # Step-by-step data cleaning logic
│   └── data_visualization.py # Chart generation using Matplotlib & Seaborn
│
├── outputs/                  # Auto-generated after running the project
│   ├── cleaned_data.csv
│   ├── chart1_salary_by_dept.png
│   ├── chart2_employee_count.png
│   ├── chart3_gender_pie.png
│   ├── chart4_age_vs_salary.png
│   ├── chart5_sales_by_country.png
│   └── chart6_correlation_heatmap.png
│
├── main.py                   # ▶ Run the full pipeline here
├── requirements.txt          # Python dependencies
└── README.md                 # You are here!
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/data_cleaning_project.git
cd data_cleaning_project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the project
```bash
python main.py
```

That's it! All cleaned data and charts will appear in the `outputs/` folder.

---

## 🧹 Data Cleaning Steps

| Step | Action | Detail |
|------|--------|--------|
| 1 | **Load Data** | Read `raw_data.csv` using Pandas |
| 2 | **Inspect** | Check data types, shape, missing values |
| 3 | **Remove Duplicates** | Drop exact duplicate rows |
| 4 | **Handle Missing Values** | Age → median · Salary → dept mean · Gender → mode |
| 5 | **Remove Outliers** | Age outside 18–65 range removed (e.g., Age=999) |
| 6 | **Fix Data Types** | Parse dates, cast Age to int, engineer new feature |
| 7 | **Save Output** | Write `outputs/cleaned_data.csv` |

---

## 📈 Visualizations Generated

| # | Chart | Insight |
|---|-------|---------|
| 1 | Box Plot — Salary by Department | Shows spread & median salary per department |
| 2 | Bar Chart — Employee Count | Headcount distribution across departments |
| 3 | Pie Chart — Gender Split | Male vs Female ratio in the workforce |
| 4 | Scatter Plot — Age vs Salary | Relationship between age, salary, and department |
| 5 | Bar Chart — Avg Sales by Country | Which country drives the most average sales |
| 6 | Heatmap — Correlation Matrix | Numerical feature correlations |

---

## 📚 Libraries Used

| Library | Purpose |
|---------|---------|
| `pandas` | Data loading, cleaning, transformation |
| `numpy` | Numerical operations |
| `matplotlib` | Base plotting engine |
| `seaborn` | High-level statistical visualizations |

---

## 💡 Key Learnings

- How to detect and handle **missing values** using domain-appropriate strategies (mean, median, mode)
- How to identify and remove **outliers** using range-based filtering
- How to engineer **new features** from existing columns (e.g., `YearsAtCompany` from `JoiningDate`)
- How to build **production-style charts** with proper labels, formatting, and color palettes
- How to structure a **data pipeline** with separate scripts for cleaning and visualization

---

## 👤 Author

**[Your Name]**  
Learning Intern  
📅 June 2026
