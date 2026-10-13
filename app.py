"""
Calc Pro — Engineering Edition
Advanced Calculator built with Python + Streamlit
Covers: Scientific, Unit Conversion, Matrix Operations, Statistics, Equation Solver

To Run: cd "C:\Users\Amey deshpande\.gemini\antigravity-ide\scratch\PPScalc"
.\.venv\Scripts\python.exe -m streamlit run app.py

"""

import streamlit as st
import math
import statistics
import numpy as np
from sympy import symbols, solve, sqrt, Rational, pretty, sympify, det, Matrix
from sympy import sin, cos, tan, asin, acos, atan, log, exp, pi, E, factorial
from sympy.parsing.sympy_parser import parse_expr

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Calc Pro — Engineering Edition",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Syne:wght@600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'JetBrains Mono', monospace;
}
h1, h2, h3, .stTabs [data-baseweb="tab"] {
    font-family: 'Syne', sans-serif !important;
}
.main-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    letter-spacing: -1px;
    margin-bottom: 0;
}
.accent { color: #6c8eff; }
.subtitle {
    font-size: 0.75rem;
    color: #64748b;
    letter-spacing: 2px;
    font-weight: 600;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}
.result-box {
    background: #1c2030;
    border: 1px solid #2a2f42;
    border-radius: 10px;
    padding: 1rem 1.5rem;
    font-size: 1.5rem;
    font-weight: 700;
    color: #34d399;
    text-align: center;
    margin-top: 0.5rem;
    font-family: 'JetBrains Mono', monospace;
    word-break: break-all;
}
.steps-box {
    background: #151820;
    border: 1px solid #2a2f42;
    border-radius: 8px;
    padding: 1rem 1.25rem;
    font-size: 0.8rem;
    color: #a3b0c8;
    white-space: pre-wrap;
    font-family: 'JetBrains Mono', monospace;
    line-height: 1.8;
}
.stat-card {
    background: #1c2030;
    border: 1px solid #2a2f42;
    border-radius: 10px;
    padding: 0.75rem 1rem;
    text-align: center;
}
.stat-label {
    font-size: 0.65rem;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
    font-family: 'Syne', sans-serif;
}
.stat-value {
    font-size: 1.2rem;
    font-weight: 700;
    color: #34d399;
    margin-top: 4px;
}
.info-badge {
    background: #1a2035;
    color: #6c8eff;
    border-radius: 6px;
    padding: 3px 10px;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.5px;
    display: inline-block;
    margin-bottom: 0.5rem;
}
.stTabs [data-baseweb="tab"] {
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 0.5px;
}
.stTabs [aria-selected="true"] {
    color: #6c8eff !important;
}
</style>
""", unsafe_allow_html=True)


# ─── Header ─────────────────────────────────────────────────────────────────
col_title, col_info = st.columns([3, 1])
with col_title:
    st.markdown('<div class="main-title">CALC <span class="accent">PRO</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Engineering Edition &nbsp;·&nbsp; Python + Streamlit</div>', unsafe_allow_html=True)
with col_info:
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("💡 Built with `numpy`, `sympy`, `math`, `statistics`")

st.divider()

# ─── Tabs ────────────────────────────────────────────────────────────────────
tabs = st.tabs(["🔬 Scientific", "📐 Unit Conversion", "🔢 Matrix", "📊 Statistics", "📝 Equations"])


# ═══════════════════════════════════════════════════════════════════════
# TAB 1 — SCIENTIFIC CALCULATOR
# ═══════════════════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown("### Scientific Calculator")
    st.markdown('<div class="info-badge">Uses Python `math` + `sympy`</div>', unsafe_allow_html=True)

    if "sci_history" not in st.session_state:
        st.session_state.sci_history = []

    col_input, col_hist = st.columns([3, 2])

    with col_input:
        expression = st.text_input(
            "Enter expression",
            placeholder="e.g.  sin(pi/6) + log(100, 10)  or  factorial(7)",
            help="Use Python math syntax. Supports: sin, cos, tan, log, sqrt, factorial, pi, e, **"
        )

        st.markdown("**Quick insert:**")
        fn_cols = st.columns(5)
        fn_buttons = [
            ("sin()", "sin()"), ("cos()", "cos()"), ("tan()", "tan()"),
            ("log()", "log()"), ("sqrt()", "sqrt()")
        ]
        for i, (label, val) in enumerate(fn_buttons):
            fn_cols[i].code(label)

        fn_cols2 = st.columns(5)
        fn_buttons2 = [
            ("asin()", "asin()"), ("acos()", "acos()"), ("atan()", "atan()"),
            ("factorial()", "factorial()"), ("pi / e", "pi / e")
        ]
        for i, (label, _) in enumerate(fn_buttons2):
            fn_cols2[i].code(label)

        angle_mode = st.radio("Angle mode", ["Radians", "Degrees"], horizontal=True)

        if st.button("⟹  Calculate", type="primary", use_container_width=True):
            if expression.strip():
                try:
                    # Allow safe sympy parsing
                    local_vars = {
                        "sin": sin, "cos": cos, "tan": tan,
                        "asin": asin, "acos": acos, "atan": atan,
                        "log": log, "sqrt": sqrt, "exp": exp,
                        "factorial": factorial,
                        "pi": pi, "e": E, "abs": abs,
                        "floor": math.floor, "ceil": math.ceil
                    }

                    expr_to_eval = expression
                    if angle_mode == "Degrees":
                        # Wrap trig functions to convert degrees to radians
                        import re
                        for fn in ["sin", "cos", "tan"]:
                            expr_to_eval = re.sub(
                                rf'\b{fn}\(', f'{fn}(pi/180*', expr_to_eval
                            )

                    result = parse_expr(expr_to_eval, local_dict=local_vars)
                    result_eval = complex(result.evalf())

                    if result_eval.imag == 0:
                        result_str = str(round(result_eval.real, 10)).rstrip('0').rstrip('.')
                    else:
                        result_str = f"{round(result_eval.real, 6)} + {round(result_eval.imag, 6)}i"

                    st.markdown(f'<div class="result-box">= {result_str}</div>', unsafe_allow_html=True)

                    st.session_state.sci_history.insert(0, {
                        "expr": expression, "result": result_str
                    })
                    if len(st.session_state.sci_history) > 15:
                        st.session_state.sci_history.pop()

                except Exception as ex:
                    st.error(f"Error: {ex}. Check your expression syntax.")
            else:
                st.warning("Please enter an expression.")

        st.markdown("---")
        st.markdown("**Syntax Reference:**")
        ref_col1, ref_col2 = st.columns(2)
        with ref_col1:
            st.code("""sin(pi/2)      → 1.0
cos(0)         → 1.0
tan(pi/4)      → 1.0
sqrt(144)      → 12.0
factorial(10)  → 3628800""")
        with ref_col2:
            st.code("""log(E)         → 1.0
log(100, 10)   → 2.0
2**10          → 1024
abs(-42)       → 42
(3+4j)**2      → complex""")

    with col_hist:
        st.markdown("**History**")
        if not st.session_state.sci_history:
            st.caption("No calculations yet.")
        else:
            for item in st.session_state.sci_history:
                with st.container(border=True):
                    st.caption(item["expr"])
                    st.markdown(f"**= {item['result']}**")
            if st.button("🗑 Clear History", use_container_width=True):
                st.session_state.sci_history = []
                st.rerun()


# ═══════════════════════════════════════════════════════════════════════
# TAB 2 — UNIT CONVERSION
# ═══════════════════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown("### Unit Conversion")
    st.markdown('<div class="info-badge">Pure Python — no external libs needed</div>', unsafe_allow_html=True)

    # Conversion data: {unit: factor_to_base}
    UNITS = {
        "Length": {
            "base": "meter",
            "units": {"Meter (m)": 1, "Kilometer (km)": 1e3, "Centimeter (cm)": 0.01,
                      "Millimeter (mm)": 0.001, "Mile (mi)": 1609.344, "Foot (ft)": 0.3048,
                      "Inch (in)": 0.0254, "Yard (yd)": 0.9144, "Nanometer (nm)": 1e-9,
                      "Light Year": 9.461e15}
        },
        "Mass": {
            "base": "kilogram",
            "units": {"Kilogram (kg)": 1, "Gram (g)": 0.001, "Pound (lb)": 0.453592,
                      "Ounce (oz)": 0.0283495, "Tonne (t)": 1000, "Milligram (mg)": 1e-6,
                      "Stone": 6.35029, "Microgram (µg)": 1e-9}
        },
        "Temperature": {"base": "special", "units": {"Celsius (°C)": 0, "Fahrenheit (°F)": 1, "Kelvin (K)": 2}},
        "Speed": {
            "base": "m/s",
            "units": {"Meter/sec (m/s)": 1, "Kilometer/hr (km/h)": 1/3.6,
                      "Mile/hr (mph)": 0.44704, "Knot": 0.514444, "Foot/sec (ft/s)": 0.3048,
                      "Mach": 343}
        },
        "Area": {
            "base": "m²",
            "units": {"Square Meter (m²)": 1, "Square Kilometer (km²)": 1e6,
                      "Square Centimeter (cm²)": 1e-4, "Square Foot (ft²)": 0.092903,
                      "Square Inch (in²)": 6.4516e-4, "Acre": 4046.86, "Hectare (ha)": 1e4,
                      "Square Mile": 2.59e6}
        },
        "Volume": {
            "base": "liter",
            "units": {"Liter (L)": 1, "Milliliter (mL)": 0.001, "Cubic Meter (m³)": 1000,
                      "Gallon (US)": 3.78541, "Quart (US)": 0.946353, "Cup (US)": 0.236588,
                      "Fluid Ounce (fl oz)": 0.0295735, "Tablespoon": 0.0147868,
                      "Teaspoon": 0.00492892, "Cubic Inch": 0.0163871}
        },
        "Energy": {
            "base": "joule",
            "units": {"Joule (J)": 1, "Kilojoule (kJ)": 1000, "Calorie (cal)": 4.184,
                      "Kilocalorie (kcal)": 4184, "Watt-hour (Wh)": 3600,
                      "Kilowatt-hour (kWh)": 3.6e6, "Electronvolt (eV)": 1.602e-19,
                      "BTU": 1055.06, "Foot-pound": 1.35582}
        },
        "Pressure": {
            "base": "pascal",
            "units": {"Pascal (Pa)": 1, "Kilopascal (kPa)": 1000, "Megapascal (MPa)": 1e6,
                      "Bar": 1e5, "PSI": 6894.76, "Atmosphere (atm)": 101325,
                      "mmHg (Torr)": 133.322, "Inch Hg": 3386.39}
        },
        "Data": {
            "base": "byte",
            "units": {"Bit": 0.125, "Byte (B)": 1, "Kilobyte (KB)": 1024,
                      "Megabyte (MB)": 1048576, "Gigabyte (GB)": 1073741824,
                      "Terabyte (TB)": 1099511627776, "Petabyte (PB)": 1.126e15,
                      "Kilobit (Kbps)": 128, "Megabit (Mbps)": 131072}
        },
        "Time": {
            "base": "second",
            "units": {"Millisecond (ms)": 0.001, "Second (s)": 1, "Minute (min)": 60,
                      "Hour (hr)": 3600, "Day": 86400, "Week": 604800,
                      "Month (avg)": 2592000, "Year": 31536000, "Decade": 315360000}
        },
        "Power": {
            "base": "watt",
            "units": {"Watt (W)": 1, "Kilowatt (kW)": 1000, "Megawatt (MW)": 1e6,
                      "Horsepower (hp)": 745.7, "BTU/hour": 0.29307}
        }
    }

    def convert_temp(value, from_unit, to_unit):
        """Special-case temperature conversion."""
        # Convert to Celsius first
        if from_unit == "Fahrenheit (°F)":
            celsius = (value - 32) * 5 / 9
        elif from_unit == "Kelvin (K)":
            celsius = value - 273.15
        else:
            celsius = value
        # Convert Celsius to target
        if to_unit == "Fahrenheit (°F)":
            return celsius * 9 / 5 + 32
        elif to_unit == "Kelvin (K)":
            return celsius + 273.15
        else:
            return celsius

    cat_col, val_col = st.columns([1, 2])
    with cat_col:
        category = st.selectbox("Category", list(UNITS.keys()))

    unit_data = UNITS[category]
    unit_list = list(unit_data["units"].keys())

    col_from, col_to = st.columns(2)
    with col_from:
        from_unit = st.selectbox("From", unit_list, index=0)
    with col_to:
        to_unit = st.selectbox("To", unit_list, index=min(1, len(unit_list)-1))

    with val_col:
        value = st.number_input("Value", value=1.0, format="%.6g")

    if st.button("⟹  Convert", type="primary", use_container_width=True):
        try:
            if category == "Temperature":
                result = convert_temp(value, from_unit, to_unit)
            else:
                factors = unit_data["units"]
                result = value * factors[from_unit] / factors[to_unit]

            # Format result
            if abs(result) >= 1e10 or (abs(result) < 1e-5 and result != 0):
                result_str = f"{result:.6e}"
            else:
                result_str = f"{result:,.8g}"

            st.markdown(
                f'<div class="result-box">{value:g} {from_unit.split("(")[-1].replace(")", "") if "(" in from_unit else from_unit} = {result_str} {to_unit.split("(")[-1].replace(")", "") if "(" in to_unit else to_unit}</div>',
                unsafe_allow_html=True
            )

            # Show formula used
            st.markdown("---")
            st.markdown("**Conversion formula:**")
            if category == "Temperature":
                st.code(f"Converts via Celsius as intermediate:\n{from_unit} → °C → {to_unit}")
            else:
                f_from = unit_data["units"][from_unit]
                f_to = unit_data["units"][to_unit]
                factor = f_from / f_to
                st.code(f"1 {from_unit} = {factor:g} {to_unit}\n{value} × {f_from:g} / {f_to:g} = {result_str}")

        except Exception as ex:
            st.error(f"Conversion error: {ex}")


# ═══════════════════════════════════════════════════════════════════════
# TAB 3 — MATRIX OPERATIONS
# ═══════════════════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown("### Matrix Operations")
    st.markdown('<div class="info-badge">Uses `numpy` + `sympy`</div>', unsafe_allow_html=True)

    def matrix_input(label, key_prefix, default, size=3):
        st.markdown(f"**{label}**")
        rows = []
        for i in range(size):
            cols = st.columns(size)
            row = []
            for j in range(size):
                val = cols[j].number_input(
                    f" ", value=float(default[i][j]),
                    key=f"{key_prefix}_{i}_{j}", label_visibility="collapsed"
                )
                row.append(val)
            rows.append(row)
        return np.array(rows)

    col_a, col_b = st.columns(2)

    with col_a:
        A = matrix_input("Matrix A (3×3)", "A",
                         [[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    with col_b:
        B = matrix_input("Matrix B (3×3)", "B",
                         [[9, 8, 7], [6, 5, 4], [3, 2, 1]])

    op_cols = st.columns(6)
    operations = ["A + B", "A − B", "A × B", "Aᵀ", "det(A)", "trace(A)"]
    selected_op = None

    for i, op in enumerate(operations):
        if op_cols[i].button(op, use_container_width=True):
            selected_op = op

    # Also allow selection via selectbox for persistence
    selected_op_sel = st.selectbox("Or select operation:", operations, label_visibility="collapsed")

    if st.button("⟹  Compute", type="primary", use_container_width=True):
        op = selected_op or selected_op_sel
        try:
            if op == "A + B":
                result = A + B
                label = "A + B"
            elif op == "A − B":
                result = A - B
                label = "A − B"
            elif op == "A × B":
                result = A @ B
                label = "A × B"
            elif op == "Aᵀ":
                result = A.T
                label = "Transpose of A"
            elif op == "det(A)":
                result = np.linalg.det(A)
                label = "det(A)"
            elif op == "trace(A)":
                result = np.trace(A)
                label = "trace(A)"

            st.markdown(f"**Result: {label}**")

            if isinstance(result, np.ndarray):
                # Format matrix nicely
                result_rounded = np.round(result, 6)
                mat_str = "\n".join(
                    "  [ " + "  ".join(f"{v:>10.4f}" for v in row) + " ]"
                    for row in result_rounded
                )
                st.markdown(f'<div class="result-box" style="text-align:left;font-size:1rem">{mat_str}</div>', unsafe_allow_html=True)

                # Extra matrix properties
                st.markdown("---")
                st.markdown("**Properties of result matrix:**")
                p_cols = st.columns(4)
                p_cols[0].metric("Rows", result.shape[0])
                p_cols[1].metric("Cols", result.shape[1])
                p_cols[2].metric("Trace", f"{np.trace(result_rounded):.4g}")
                p_cols[3].metric("det", f"{np.linalg.det(result_rounded):.4g}")

            else:
                st.markdown(f'<div class="result-box">{op} = {round(result, 8)}</div>', unsafe_allow_html=True)

            # Show numpy code used
            st.markdown("---")
            st.markdown("**Python code that ran:**")
            code_map = {
                "A + B": "result = A + B",
                "A − B": "result = A - B",
                "A × B": "result = A @ B          # @ is matrix multiply",
                "Aᵀ": "result = A.T             # .T is transpose",
                "det(A)": "result = np.linalg.det(A)",
                "trace(A)": "result = np.trace(A)"
            }
            st.code(f"import numpy as np\nA = np.array({A.tolist()})\nB = np.array({B.tolist()})\n{code_map.get(op, '')}", language="python")

        except Exception as ex:
            st.error(f"Matrix operation error: {ex}")

    # Bonus: eigenvalues
    st.markdown("---")
    st.markdown("**Bonus: Eigenvalues & Eigenvectors of A**")
    if st.button("Compute Eigenvalues of A"):
        try:
            eigenvalues, eigenvectors = np.linalg.eig(A)
            e_cols = st.columns(len(eigenvalues))
            for i, (val, col) in enumerate(zip(eigenvalues, e_cols)):
                col.metric(f"λ{i+1}", f"{round(val.real, 4)}" + (f"+{round(val.imag,4)}i" if val.imag != 0 else ""))
            st.code(f"eigenvalues, eigenvectors = np.linalg.eig(A)\n# λ = {[round(v.real, 4) for v in eigenvalues]}", language="python")
        except Exception as ex:
            st.error(f"Eigenvalue error: {ex}")


# ═══════════════════════════════════════════════════════════════════════
# TAB 4 — STATISTICS
# ═══════════════════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown("### Statistics Calculator")
    st.markdown('<div class="info-badge">Uses Python built-in `statistics` + `numpy`</div>', unsafe_allow_html=True)

    data_input = st.text_area(
        "Enter your dataset (comma or space separated)",
        value="12, 45, 23, 78, 34, 56, 90, 11, 67, 43, 29, 88, 72, 15, 51",
        height=80,
        help="You can paste any list of numbers separated by commas or spaces."
    )

    show_steps = st.checkbox("Show step-by-step working", value=True)

    if st.button("⟹  Analyse", type="primary", use_container_width=True):
        try:
            import re
            nums = [float(x) for x in re.split(r'[,\s]+', data_input.strip()) if x]
            if len(nums) < 2:
                st.error("Please enter at least 2 numbers.")
            else:
                n = len(nums)
                sorted_nums = sorted(nums)

                # ── Core stats using `statistics` module ──
                mean = statistics.mean(nums)
                median = statistics.median(nums)
                stdev = statistics.stdev(nums)          # sample std dev
                pstdev = statistics.pstdev(nums)        # population std dev
                variance = statistics.variance(nums)
                pvariance = statistics.pvariance(nums)

                try:
                    mode_val = statistics.mode(nums)
                    mode_str = str(mode_val)
                except statistics.StatisticsError:
                    mode_str = "No unique mode"

                # ── Additional stats via numpy ──
                q1 = float(np.percentile(nums, 25))
                q3 = float(np.percentile(nums, 75))
                iqr = q3 - q1
                geo_mean = float(np.exp(np.mean(np.log(np.abs(nums))))) if all(x > 0 for x in nums) else "N/A (negative values)"
                skewness = float(np.mean(((np.array(nums) - mean) / pstdev) ** 3)) if pstdev > 0 else 0
                kurtosis = float(np.mean(((np.array(nums) - mean) / pstdev) ** 4)) - 3 if pstdev > 0 else 0

                # Display stat cards
                stat_items = [
                    ("Count (n)", n),
                    ("Sum", round(sum(nums), 4)),
                    ("Mean (μ)", round(mean, 4)),
                    ("Median", round(median, 4)),
                    ("Mode", mode_str),
                    ("Std Dev (s)", round(stdev, 4)),
                    ("Pop Std Dev (σ)", round(pstdev, 4)),
                    ("Variance", round(variance, 4)),
                    ("Min", min(nums)),
                    ("Max", max(nums)),
                    ("Range", max(nums) - min(nums)),
                    ("Q1 (25%)", round(q1, 4)),
                    ("Q3 (75%)", round(q3, 4)),
                    ("IQR", round(iqr, 4)),
                    ("Geo. Mean", round(geo_mean, 4) if isinstance(geo_mean, float) else geo_mean),
                    ("Skewness", round(skewness, 4)),
                    ("Kurtosis", round(kurtosis, 4)),
                    ("Coeff. Variation", f"{round(stdev/mean*100, 2)}%" if mean != 0 else "N/A"),
                ]

                cols = st.columns(3)
                for i, (label, val) in enumerate(stat_items):
                    with cols[i % 3]:
                        st.markdown(
                            f'<div class="stat-card"><div class="stat-label">{label}</div><div class="stat-value">{val}</div></div>',
                            unsafe_allow_html=True
                        )
                    if (i + 1) % 3 == 0:
                        st.markdown("")  # spacing

                # ── Step-by-step working ──
                if show_steps:
                    st.markdown("---")
                    st.markdown("**Step-by-step working:**")
                    steps = f"""DATASET  : {nums}
SORTED   : {sorted_nums}
N        : {n}

MEAN (μ) : Σx / n = {round(sum(nums), 4)} / {n} = {round(mean, 4)}

MEDIAN   : {'Middle value' if n % 2 == 1 else 'Average of two middle values'}
           Position(s) = {n//2 + (1 if n%2 else 0)} (1-indexed)
           Value = {round(median, 4)}

VARIANCE : Σ(x - μ)² / (n-1)   [sample]
           = {round(variance, 4)}

STD DEV  : √Variance = √{round(variance, 4)} = {round(stdev, 4)}

Q1       : {round(q1, 4)}   (25th percentile)
Q3       : {round(q3, 4)}   (75th percentile)
IQR      : Q3 - Q1 = {round(iqr, 4)}

SKEWNESS : {round(skewness, 4)}  {'(right skewed)' if skewness > 0 else '(left skewed)' if skewness < 0 else '(symmetric)'}
KURTOSIS : {round(kurtosis, 4)}  {'(leptokurtic - heavy tails)' if kurtosis > 0 else '(platykurtic - light tails)' if kurtosis < 0 else '(mesokurtic - normal)'}"""

                    st.markdown(f'<div class="steps-box">{steps}</div>', unsafe_allow_html=True)

                # ── Python code used ──
                st.markdown("---")
                st.markdown("**Python code that ran:**")
                st.code("""import statistics
import numpy as np

data = [...]                         # your dataset

mean    = statistics.mean(data)
median  = statistics.median(data)
stdev   = statistics.stdev(data)     # sample std deviation
mode    = statistics.mode(data)
variance= statistics.variance(data)

q1 = np.percentile(data, 25)        # first quartile
q3 = np.percentile(data, 75)        # third quartile
iqr = q3 - q1                       # interquartile range""", language="python")

        except ValueError:
            st.error("Invalid input. Please enter numbers only, separated by commas or spaces.")
        except Exception as ex:
            st.error(f"Statistics error: {ex}")


# ═══════════════════════════════════════════════════════════════════════
# TAB 5 — EQUATION SOLVER
# ═══════════════════════════════════════════════════════════════════════
with tabs[4]:
    st.markdown("### Equation Solver")
    st.markdown('<div class="info-badge">Uses `sympy` — symbolic math engine</div>', unsafe_allow_html=True)

    eq_type = st.selectbox("Equation type", [
        "Linear:  ax + b = 0",
        "Quadratic:  ax² + bx + c = 0",
        "2×2 System of Equations",
        "Cubic:  ax³ + bx² + cx + d = 0",
        "Custom Symbolic Expression"
    ])

    x, y = symbols('x y')

    if eq_type.startswith("Linear"):
        col1, col2 = st.columns(2)
        a = col1.number_input("a (coefficient of x)", value=2.0)
        b = col2.number_input("b (constant)", value=6.0)
        st.latex(f"{a}x + {b} = 0")

        if st.button("⟹  Solve", type="primary"):
            if a == 0:
                st.error("'a' cannot be 0 for a linear equation.")
            else:
                sol = solve(a*x + b, x)
                st.markdown(f'<div class="result-box">x = {sol[0]}</div>', unsafe_allow_html=True)
                steps = f"""LINEAR EQUATION: ax + b = 0
Given: {a}x + {b} = 0

Step 1: Move constant to right side
        {a}x = -{b}

Step 2: Divide both sides by {a}
        x = -{b} / {a}
        x = {float(-b/a):.6g}"""
                st.markdown(f'<div class="steps-box">{steps}</div>', unsafe_allow_html=True)
                st.code(f"from sympy import symbols, solve\nx = symbols('x')\nsolution = solve({a}*x + {b}, x)\nprint(solution)  # → {sol}", language="python")

    elif eq_type.startswith("Quadratic"):
        col1, col2, col3 = st.columns(3)
        a = col1.number_input("a (x²)", value=1.0)
        b = col2.number_input("b (x)", value=-5.0)
        c = col3.number_input("c (constant)", value=6.0)
        st.latex(f"{a}x^2 + ({b})x + ({c}) = 0")

        if st.button("⟹  Solve", type="primary"):
            if a == 0:
                st.error("'a' cannot be 0. Use Linear solver instead.")
            else:
                discriminant = b**2 - 4*a*c
                sols = solve(a*x**2 + b*x + c, x)

                st.markdown("**Solutions:**")
                r_cols = st.columns(len(sols))
                for i, (sol, col) in enumerate(zip(sols, r_cols)):
                    col.markdown(f'<div class="result-box" style="font-size:1.1rem">x{i+1} = {sol.evalf(6)}</div>', unsafe_allow_html=True)

                disc_info = "Two distinct real roots" if discriminant > 0 else ("One repeated real root" if discriminant == 0 else "Two complex conjugate roots")
                steps = f"""QUADRATIC EQUATION: ax² + bx + c = 0
Given: {a}x² + {b}x + {c} = 0

Step 1: Compute Discriminant (Δ)
        Δ = b² - 4ac
        Δ = ({b})² - 4({a})({c})
        Δ = {b**2} - {4*a*c}
        Δ = {discriminant}

Step 2: Interpret Δ
        Δ {'>' if discriminant > 0 else '=' if discriminant == 0 else '<'} 0  →  {disc_info}

Step 3: Apply Quadratic Formula
        x = (−b ± √Δ) / 2a"""
                for i, sol in enumerate(sols):
                    steps += f"\n        x{i+1} = {sol.evalf(6)}"
                st.markdown(f'<div class="steps-box">{steps}</div>', unsafe_allow_html=True)
                st.code(f"from sympy import symbols, solve\nx = symbols('x')\nsolutions = solve({a}*x**2 + {b}*x + {c}, x)\nprint(solutions)  # → {sols}", language="python")

    elif eq_type.startswith("2×2"):
        st.markdown("**Equation 1:&nbsp; a₁x + b₁y = c₁**")
        col1, col2, col3 = st.columns(3)
        a1 = col1.number_input("a₁", value=2.0, key="sa1")
        b1 = col2.number_input("b₁", value=3.0, key="sb1")
        c1 = col3.number_input("c₁", value=7.0, key="sc1")

        st.markdown("**Equation 2:&nbsp; a₂x + b₂y = c₂**")
        col1, col2, col3 = st.columns(3)
        a2 = col1.number_input("a₂", value=1.0, key="sa2")
        b2 = col2.number_input("b₂", value=-1.0, key="sb2")
        c2 = col3.number_input("c₂", value=1.0, key="sc2")

        st.latex(rf"{a1}x + {b1}y = {c1}")
        st.latex(rf"{a2}x + ({b2})y = {c2}")

        if st.button("⟹  Solve", type="primary"):
            sols = solve([a1*x + b1*y - c1, a2*x + b2*y - c2], [x, y])
            if not sols:
                st.error("No unique solution — system may be inconsistent or dependent.")
            else:
                xv, yv = sols[x], sols[y]
                col1, col2 = st.columns(2)
                col1.markdown(f'<div class="result-box">x = {xv.evalf(6)}</div>', unsafe_allow_html=True)
                col2.markdown(f'<div class="result-box">y = {yv.evalf(6)}</div>', unsafe_allow_html=True)
                D = a1*b2 - a2*b1
                Dx = c1*b2 - c2*b1
                Dy = a1*c2 - a2*c1
                steps = f"""2×2 SYSTEM — CRAMER'S RULE

Coefficient matrix D = |a1 b1| = |{a1} {b1}|
                        |a2 b2|   |{a2} {b2}|

D  = a1*b2 - a2*b1 = {a1}*{b2} - {a2}*{b1} = {D}
Dx = c1*b2 - c2*b1 = {c1}*{b2} - {c2}*{b1} = {Dx}
Dy = a1*c2 - a2*c1 = {a1}*{c2} - {a2}*{c1} = {Dy}

x = Dx / D = {Dx} / {D} = {float(Dx/D):.6g}
y = Dy / D = {Dy} / {D} = {float(Dy/D):.6g}"""
                st.markdown(f'<div class="steps-box">{steps}</div>', unsafe_allow_html=True)
                st.code(f"""from sympy import symbols, solve
x, y = symbols('x y')
solutions = solve([
    {a1}*x + {b1}*y - {c1},
    {a2}*x + {b2}*y - {c2}
], [x, y])
print(solutions)  # → {{x: {xv}, y: {yv}}}""", language="python")

    elif eq_type.startswith("Cubic"):
        col1, col2, col3, col4 = st.columns(4)
        a = col1.number_input("a (x³)", value=1.0)
        b = col2.number_input("b (x²)", value=-6.0)
        c = col3.number_input("c (x)", value=11.0)
        d = col4.number_input("d (constant)", value=-6.0)
        st.latex(f"{a}x^3 + ({b})x^2 + ({c})x + ({d}) = 0")

        if st.button("⟹  Solve", type="primary"):
            if a == 0:
                st.error("'a' cannot be 0. Use Quadratic or Linear solver.")
            else:
                sols = solve(a*x**3 + b*x**2 + c*x + d, x)
                real_sols = [s for s in sols if s.is_real]
                complex_sols = [s for s in sols if not s.is_real]

                if real_sols:
                    st.markdown(f"**{len(real_sols)} real root(s):**")
                    r_cols = st.columns(len(real_sols))
                    for i, (sol, col) in enumerate(zip(real_sols, r_cols)):
                        col.markdown(f'<div class="result-box" style="font-size:1rem">x{i+1} = {round(float(sol), 6)}</div>', unsafe_allow_html=True)

                if complex_sols:
                    st.markdown(f"**{len(complex_sols)} complex root(s):**")
                    for sol in complex_sols:
                        st.code(str(sol.evalf(6)))

                steps = f"""CUBIC EQUATION: ax³ + bx² + cx + d = 0
Given: {a}x³ + {b}x² + {c}x + {d} = 0

Method: Symbolic factoring via SymPy
All roots (symbolic): {sols}
Real roots: {real_sols}
Complex roots: {complex_sols}

Verification:"""
                for sol in real_sols:
                    v = a*sol**3 + b*sol**2 + c*sol + d
                    steps += f"\n  f({round(float(sol),4)}) = {round(float(v.evalf()), 8)} ≈ 0 ✓"
                st.markdown(f'<div class="steps-box">{steps}</div>', unsafe_allow_html=True)
                st.code(f"""from sympy import symbols, solve
x = symbols('x')
solutions = solve({a}*x**3 + {b}*x**2 + {c}*x + {d}, x)
print(solutions)  # → {sols}""", language="python")

    elif eq_type.startswith("Custom"):
        st.markdown("Enter any equation or expression in terms of **x** (and optionally **y**).")
        custom_eq = st.text_input(
            "Expression (set equal to 0)",
            value="x**4 - 5*x**2 + 4",
            help="e.g.  x**3 - 2*x - 5  or  sin(x) - x/2"
        )
        solve_for = st.radio("Solve for", ["x", "y"], horizontal=True)

        if st.button("⟹  Solve", type="primary"):
            try:
                expr_sym = sympify(custom_eq)
                target = x if solve_for == "x" else y
                sols = solve(expr_sym, target)

                if not sols:
                    st.warning("SymPy found no closed-form solutions. The equation may need numerical methods.")
                else:
                    st.markdown(f"**Solutions for {solve_for}:**")
                    for i, sol in enumerate(sols):
                        numerical = sol.evalf(8)
                        st.markdown(f'<div class="result-box" style="font-size:1rem">{solve_for}{i+1} = {sol} &nbsp;≈&nbsp; {numerical}</div>', unsafe_allow_html=True)

                st.code(f"""from sympy import symbols, solve, sympify
x = symbols('x')
expr = sympify('{custom_eq}')
solutions = solve(expr, x)
print(solutions)""", language="python")

            except Exception as ex:
                st.error(f"Parse error: {ex}. Make sure to use Python syntax (** for powers, * for multiply).")


# ─── Footer ──────────────────────────────────────────────────────────────────
st.divider()
st.markdown("""
<div style="text-align:center; color:#64748b; font-size:0.75rem; padding:0.5rem 0; font-family:'JetBrains Mono', monospace">
    Calc Pro — Engineering Edition &nbsp;|&nbsp;
    Built with Python · Streamlit · NumPy · SymPy · statistics &nbsp;|&nbsp;
    Engineering Python and Problem Solving Mini Project
</div>
""", unsafe_allow_html=True)
