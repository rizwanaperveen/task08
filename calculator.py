import streamlit as st

def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    if num2 == 0:
        return "Error: Division by zero!"
    return num1 / num2

st.title("Simple Calculator")

# Input for numbers
number1 = st.number_input("Enter first number", value=0.0)
number2 = st.number_input("Enter second number", value=0.0)

# Operation selection
operation = st.selectbox("Select operation", ("Add", "Subtract", "Multiply", "Divide"))

result = None

if st.button("Calculate"):
    if operation == "Add":
        result = add(number1, number2)
    elif operation == "Subtract":
        result = subtract(number1, number2)
    elif operation == "Multiply":
        result = multiply(number1, number2)
    elif operation == "Divide":
        result = divide(number1, number2)

if result is not None:
    st.success(f"Result: {result}")
