# Calc Pro — Engineering Edition 🧮
### Advanced Calculator | Engineering Python & Problem Solving — Mini Project

A fully browser-accessible, feature-rich calculator built entirely in **Python** using Streamlit.

---

## 📦 Libraries Used

| Library | Purpose |
|---|---|
| `streamlit` | Web UI framework — runs Python in the browser |
| `numpy` | Matrix operations, percentiles, eigenvalues |
| `sympy` | Symbolic math — exact equation solving |
| `math` | Built-in trig, log, sqrt functions |
| `statistics` | Built-in mean, median, stdev, mode |
| `re` | Regular expressions for parsing input |

---

## 🚀 How to Run Locally

### Step 1 — Install Python (3.9 or above)
Download from https://python.org

### Step 2 — Install dependencies
Open terminal in this folder and run:
```bash
pip install -r requirements.txt
```

### Step 3 — Run the app
```bash
streamlit run app.py
```

This opens the app at **http://localhost:8501** in your browser automatically.

---

## ☁️ Deploy Free Online (Streamlit Cloud)

1. Upload this project to a GitHub repository
2. Go to https://streamlit.io/cloud
3. Sign in with GitHub → click **"New app"**
4. Select your repo and set `app.py` as the main file
5. Click **Deploy** — your app gets a public URL instantly!

---

## 🔬 Features

### Tab 1 — Scientific Calculator
- Supports: `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `log`, `sqrt`, `factorial`, `pi`, `e`, `abs`
- Degree / Radian mode toggle
- Full calculation history
- Powered by `sympy.parse_expr` for safe, accurate evaluation

### Tab 2 — Unit Conversion
- **10 categories:** Length, Mass, Temperature, Speed, Area, Volume, Energy, Pressure, Data, Time, Power
- **50+ units** total
- Special-case temperature conversion (°C ↔ °F ↔ K)
- Shows the exact formula used

### Tab 3 — Matrix Operations (3×3)
- Addition, Subtraction, Multiplication
- Transpose, Determinant, Trace
- Eigenvalues & Eigenvectors (bonus)
- Shows the actual `numpy` code that ran

### Tab 4 — Statistics
- **17 statistics** computed: mean, median, mode, std dev (sample + population), variance, Q1, Q3, IQR, min, max, range, geometric mean, skewness, kurtosis, coefficient of variation
- Full step-by-step working shown
- Uses both `statistics` (built-in) and `numpy`

### Tab 5 — Equation Solver
- **Linear** equations (ax + b = 0) with steps
- **Quadratic** equations with discriminant analysis
- **2×2 System** of equations via Cramer's Rule
- **Cubic** equations (symbolic)
- **Custom** symbolic expressions
- All powered by `sympy` — exact symbolic solutions

---

## 📁 Project Structure

```
calc_pro/
├── app.py            ← Main Streamlit application (all Python)
├── requirements.txt  ← Dependencies
└── README.md         ← This file
```

---

*Built with ❤️ using Python — Engineering Python and Problem Solving Mini Project*
