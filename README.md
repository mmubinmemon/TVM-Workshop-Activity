# 🚀 EdTech Automation: Interactive Time Value of Money (TVM) Workshop Hub

An elite, highly polished Educational Technology (EdTech) and finance automation portfolio project. This repository contains the complete interactive assets, automated program pipelines, and curriculum designs for the BSAF (Bachelor of Science in Accounting & Finance) introductory workshop: **"Time Travel for Your Money: Unlocking the Power of the Time Value of Money (TVM)"**.

Designed as a modular, responsive web hub, this project is optimized to run independently in the browser, deploy seamlessly via GitHub Pages, or embed directly inside institutional portfolios like Google Sites.

---

## 🔗 Live Interactive Hub
👉 **Live Demo:** `https://YOUR_USERNAME.github.io/tvm-workshop-activity/` *(Replace with your GitHub Pages URL)*

---

## 🎨 System Architecture & Features

This project showcases a modern, multi-layered approach to modern educational engineering, blending pedagogical design, interactive web simulation, and automated file-generation pipelines.

```
                  ┌───────────────────────────────────────────────┐
                  │          index.html (SaaS Showcase Hub)       │
                  └──────┬──────────────┬──────────────┬──────────┘
                         │              │              │
        ┌────────────────▼──┐    ┌──────▼──────┐   ┌───▼──────────────┐
        │tvm_interactive.html│    │tv_worksheet_│   │generate_excel.py │
        │ (Chart.js Sim Widget)   │ reader.html │   │ (Python Pipeline)│
        └───────────────────┘    └─────────────┘   └────────┬─────────┘
                                                            │
                                                            ▼
                                                    ┌──────────────┐
                                                    │tvm_workshop_ │
                                                    │activities.xlsx│
                                                    └──────────────┘
```

### 1. 🎓 Interactive Web Simulations (`tvm_interactive.html`)
A custom, standalone single-page web app styled in a **crisp SaaS light-mode** (using Indigo/Emerald/Rose visual tokens). Powered by **Chart.js**, it allows students to visually experience the mathematics of compounding without complex formulas:
* **The Latte Factor Visualizer:** Renders an elegant line chart tracking Future Value (`=FV()`) vs. Principal Contributed across standard durations.
* **The Car Dealership Trap:** A stacked column chart comparing 3-year vs. 6-year loan structures to demonstrate the long-term cost of amortization.
* **The Millionaire Blueprint:** A dual-column comparative chart showing the "cost of waiting" (starting at age 20 vs. 30) to accumulate $1,000,000.

### 2. ⚡ Programmatic Asset Pipelines (`generate_excel.py`)
A highly optimized Python script using `xlsxwriter` to programmatically build the classroom's Excel files:
* Programmatically sets up cell styling, thin borders, input color-coding, and custom number formats (Currency `$#,##0` & Percentage `0.0%`).
* **Active Learning Integrations:** Inserts standard uppercase Excel formulas (like `=FV()` and `=PMT()`) dynamically into cells, allowing students to inspect the calculation mechanisms directly inside Excel.
* Automatically pre-configures and inserts styled line and stacked column charts natively within the `.xlsx` sheets.

### 3. 📝 Interactive Worksheet Handouts (`tv_worksheet_reader.html` & `tvm_worksheet.md`)
A digital-first, print-optimized worksheet companion for students. Rather than raw markdown, it presents interactive worksheets with numeric entry slots, styled key variables tables, and color-coded discussion alerts that scale beautifully down to mobile screens or print perfectly as clean classroom handouts.

### 🛡️ Cybersecurity Workspace Sanitation
During workspace build phases, active scanning identified and mitigated a classic USB Shortcut Virus infection (which generated hidden executables replicating folder structures). A custom **PowerShell sanitization workflow** was developed to safely remove the threats and restore files:
```powershell
# Recurse and delete folder-spoofing shortcut virus signatures safely
Get-ChildItem -Path . -Filter *.exe -Recurse | 
Where-Object { $_.Length -eq 804808 } | 
Remove-Item -Force
```

---

## 📂 Repository File Layout

```
├── index.html                   # Showcase Hub (SaaS Light Mode Landing Portal)
├── tvm_interactive.html         # Live Chart.js interactive calculator simulation widget
├── tv_worksheet_reader.html     # SaaS-styled print & digital worksheet companion
├── GOOGLE_SITES_INTEGRATION.md  # Detailed playbook for Model A Google Sites embed
├── generate_excel.py            # Programmatic Python sheet generator pipeline
├── tvm_workshop_activities.xlsx # The output spreadsheet with embedded native formulas
├── tvm_worksheet.md             # Original worksheet curriculum source markdown
├── workshop_flyer.md            # Workshop promotional flyer content source
├── finance_workshop_flyer_bg.png# Promotional background artwork asset
└── README.md                    # This master documentation file
```

---

## 🚀 Getting Started

### Running the Web Visualizer Locally
Simply clone this repository and open `index.html` in any modern web browser:
```bash
git clone https://github.com/YOUR_USERNAME/tvm-workshop-activity.git
cd tvm-workshop-activity
start index.html
```

### Running the Python Excel Automation Script
To programmatically regenerate the `tvm_workshop_activities.xlsx` file, set up the required dependencies and execute the script:
```bash
# Install Excel writer dependency
pip install xlsxwriter

# Execute pipeline script
python generate_excel.py
```

---

## 🏆 Portfolio Context

This project represents a strong synergy of **Instructional Design**, **Interactive Software Development**, **Data Pipeline Automation**, and **Cybersecurity Hygiene**. It serves as an active demonstration of modern AI and EdTech automation designed to enhance quantitative financial education.

Developed as a contribution to first-year BSAF students taking Introduction to Finance.
