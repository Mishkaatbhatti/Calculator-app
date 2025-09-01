import streamlit as st
import sympy as sp

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Smart Scientific Calculator")

st.write("Enter a mathematical expression and I’ll calculate it for you!")

# Define log10 manually using lambda with Sympy log base 10
log10 = lambda x: sp.log(x, 10)

# Allowed functions and symbols
allowed_symbols = {
    "sin": sp.sin,
    "cos": sp.cos,
    "tan": sp.tan,
    "asin": sp.asin,
    "acos": sp.acos,
    "atan": sp.atan,
    "log": sp.log,     # natural log
    "ln": sp.log,      # alias for natural log
    "log10": log10,    # log base 10
    "exp": sp.exp,
    "sqrt": sp.sqrt,
    "pi": sp.pi,
    "E": sp.E
}

expression = st.text_input("Enter expression (e.g., sin(pi/2) + log10(1000))", "")

result = None

if st.button("Calculate"):
    try:
        expr = sp.sympify(expression, locals=allowed_symbols)
        result = expr.evalf()
    except Exception as e:
        st.error(f"Invalid expression: {e}")

# Show result
if result is not None:
    st.success(f"Result: {result}")
