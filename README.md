# AQI Analysis Project

This project analyzes global Air Quality Index (AQI) data using **Python**, **NumPy**, and **pandas**.

## Dataset

The dataset used in this project is stored in `data/aqi_clean.csv` and contains:

- `Date` – Date of AQI measurement
- `Country` – Country name
- `Status` – AQI category (Good, Moderate, etc.)
- `AQI Value` – Numeric AQI value

## Project Structure

```text
aqi_aqi_project/
├── data/
│   └── aqi_clean.csv
├── notebooks/
│   └── 01_exploratory_analysis.ipynb
├── src/
│   └── aqi_analysis.py
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Features

- Load and inspect AQI dataset
- Basic summary statistics and dataset information
- Average AQI by country
- Top 10 cleanest and most polluted countries
- AQI status distribution (Good, Moderate, etc.)
- Daily AQI trend visualization for a specific country (e.g., India)
- Jupyter Notebook for exploratory data analysis (EDA)

## Installation

1. Clone or download this repository.
2. (Optional but recommended) Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac / Linux
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## How to Run

### Option 1 – Run main script

From the project root folder:

```bash
python main.py
```

This will:
- Print basic dataset summary
- Show top cleanest and most polluted countries
- Show AQI status distribution
- Attempt to plot AQI trend for India (if data is available)

### Option 2 – Run analysis module directly

```bash
python -m src.aqi_analysis
```

### Option 3 – Use the Jupyter Notebook

```bash
jupyter notebook notebooks/01_exploratory_analysis.ipynb
```

## Uploading to GitHub

1. Initialize Git in the project folder:

   ```bash
   git init
   git add .
   git commit -m "Initial commit: AQI analysis project"
   ```

2. Create a new repository on GitHub (e.g., `aqi-analysis-project`).

3. Add the remote and push:

   ```bash
   git remote add origin https://github.com/<your-username>/aqi-analysis-project.git
   git branch -M main
   git push -u origin main
   ```

After this, your complete AQI project will be available on GitHub.
