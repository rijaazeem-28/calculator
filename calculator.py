import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", layout="centered")


if "expression" not in st.session_state:
    st.session_state.expression = ""
if "result" not in st.session_state:
    st.session_state.result = ""
if "history" not in st.session_state:
    st.session_state.history = []

SAFE_NAMES = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh,
    "log": math.log10, "ln": math.log, "sqrt": math.sqrt,
    "exp": math.exp, "factorial": math.factorial,
    "pi": math.pi, "e": math.e, "abs": abs, "round": round,
    "radians": math.radians, "degrees": math.degrees,
}


def evaluate(expr: str) -> str:
    """Safely evaluate a math expression typed/built by the user."""
    if not expr.strip():
        return ""
    try:
        safe_expr = expr.replace("^", "**")
        result = eval(safe_expr, {"__builtins__": {}}, SAFE_NAMES)
        return str(result)
    except ZeroDivisionError:
        return "Error: division by zero"
    except Exception:
        return "Error: invalid expression"


def calculate():
    st.session_state.result = evaluate(st.session_state.expression)
    if st.session_state.result and "Error" not in st.session_state.result:
        st.session_state.history.insert(
            0, f"{st.session_state.expression} = {st.session_state.result}"
        )
        st.session_state.history = st.session_state.history[:8]


def append_to_expr(value: str):
    st.session_state.expression += value
    st.session_state.result = ""


def clear_expr():
    st.session_state.expression = ""
    st.session_state.result = ""


def backspace():
    st.session_state.expression = st.session_state.expression[:-1]
    st.session_state.result = ""


st.title("Scientific Calculator by Rija")
st.caption(
    "Type an expression on your keyboard and press **Enter**, "
    "or build one using the buttons below with your mouse."
)

st.text_input(
    "Expression",
    key="expression",
    on_change=calculate,
    placeholder="e.g. sin(pi/2) + sqrt(16)",
    label_visibility="collapsed",
)

if st.session_state.result:
    st.markdown(f"## = {st.session_state.result}")

st.divider()

# Button layout: each inner list is one row of the calculator
rows = [
    ["(", ")", "C", "⌫", "/"],
    ["7", "8", "9", "^", "*"],
    ["4", "5", "6", "sqrt(", "-"],
    ["1", "2", "3", "!", "+"],
    ["0", ".", "pi", "e", "="],
    ["sin(", "cos(", "tan(", "log(", "ln("],
    ["asin(", "acos(", "atan(", "exp(", "abs("],
]

for row in rows:
    cols = st.columns(len(row))
    for col, label in zip(cols, row):
        with col:
            if label == "C":
                st.button("C", key="btn_C", on_click=clear_expr, use_container_width=True)
            elif label == "⌫":
                st.button("⌫", key="btn_bs", on_click=backspace, use_container_width=True)
            elif label == "=":
                st.button(
                    "=", key="btn_eq", on_click=calculate,
                    use_container_width=True, type="primary",
                )
            elif label == "!":
                st.button(
                    "!", key="btn_fact", on_click=append_to_expr,
                    args=("factorial(",), use_container_width=True,
                )
            else:
                st.button(
                    label, key=f"btn_{label}", on_click=append_to_expr,
                    args=(label,), use_container_width=True,
                )


