"""
=============================================================
  Data Cleaning & Visualization Project
  main.py — Run the full pipeline in one go
=============================================================
  Run: python main.py
"""

import subprocess
import sys
import os

def run_script(script_path, label):
    print(f"\n{'='*55}")
    print(f"  ▶  Running: {label}")
    print(f"{'='*55}")
    result = subprocess.run([sys.executable, script_path], capture_output=False)
    if result.returncode != 0:
        print(f"❌ Error running {label}")
        sys.exit(1)
    print(f"✅ {label} completed successfully!\n")

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print("\n🚀 Starting Data Cleaning & Visualization Pipeline...")

    run_script("scripts/data_cleaning.py", "Data Cleaning")
    run_script("scripts/data_visualization.py", "Data Visualization")

    print("\n🎉 PIPELINE COMPLETE!")
    print("📁 Check the 'outputs/' folder for:")
    print("   • cleaned_data.csv")
    print("   • chart1_salary_by_dept.png")
    print("   • chart2_employee_count.png")
    print("   • chart3_gender_pie.png")
    print("   • chart4_age_vs_salary.png")
    print("   • chart5_sales_by_country.png")
    print("   • chart6_correlation_heatmap.png\n")
