import streamlit as st

# Conversion functions
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

# Streamlit UI
st.title("🌡️ Temperature Calculator")

# Step 1: Select input unit
input_unit = st.selectbox("Select input temperature unit", ["Celsius", "Fahrenheit", "Kelvin"])

# Step 2: Enter temperature value
temp_value = st.number_input(f"Enter temperature in {input_unit}", format="%.2f")

# Step 3: Convert button
if st.button("Convert"):
    # Step 3: Select output unit (excluding input unit)
    output_units = [unit for unit in ["Celsius", "Fahrenheit", "Kelvin"] if unit != input_unit]
    output_unit = st.selectbox("Convert to", output_units)

    # Step 4: Perform conversion
    if input_unit == "Celsius":
        if output_unit == "Fahrenheit":
            result = celsius_to_fahrenheit(temp_value)
        else:
            result = celsius_to_kelvin(temp_value)

    elif input_unit == "Fahrenheit":
        if output_unit == "Celsius":
            result = fahrenheit_to_celsius(temp_value)
        else:
            result = fahrenheit_to_kelvin(temp_value)

    elif input_unit == "Kelvin":
        if output_unit == "Celsius":
            result = kelvin_to_celsius(temp_value)
        else:
            result = kelvin_to_fahrenheit(temp_value)

    # Step 4: Show result
    st.success(f"Temperature in {output_unit}: {result:.2f}")








