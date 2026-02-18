import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- PAGE CONFIG ---
st.set_page_config(page_title="Physicist Portfolio", page_icon="⚛️")

# --- SIDEBAR: Profile Info ---
with st.sidebar:
    st.image("https://www.placecage.com/200/200", caption="Lefteris Dimitriou") # Replace with your photo
    st.title("Contact Information")
    st.write("📧 leftedimi@gmail.com")
    #st.write("🔗 [Google Scholar](https://scholar.google.com)")
    st.write("🖥️ [GitHub](https://github.com)")

# --- MAIN SECTION: Introduction ---
st.title("⚛️ Welcome to My Research Lab")
st.markdown("""
Welcome! I am a researcher specializing in **Condensed Matter Physics**. 
My work focuses on the intersection of computational modeling and experimental validation.
""")

# --- RESEARCH SECTION: LaTeX Support ---
st.header("Current Research Focus")
st.write("I am currently investigating the Schrödinger equation for non-linear systems:")
st.latex(r'''
i\hbar \frac{\partial}{\partial t} \Psi(\mathbf{r},t) = \left [ -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r},t) \right ] \Psi(\mathbf{r},t)
''')

# --- INTERACTIVE SECTION: A Simple Physics Demo ---
st.header("Interactive Wave Generator")
st.write("Adjust the parameters below to see how the wave function changes.")

# User inputs
col1, col2 = st.columns(2)
with col1:
    amplitude = st.slider("Amplitude", 0.1, 5.0, 1.0)
with col2:
    frequency = st.slider("Frequency (Hz)", 1, 20, 5)

# Physics calculation
t = np.linspace(0, 1, 500)
y = amplitude * np.sin(2 * np.pi * frequency * t)

# Plotting
fig, ax = plt.subplots()
ax.plot(t, y, color='purple')
ax.set_xlabel('Time (s)')
ax.set_ylabel('Displacement')
ax.grid(True)

st.pyplot(fig)

# --- PUBLICATIONS TABLE ---
st.header("Selected Publications")
data = {
    "Year": [2025, 2024, 2023],
    "Title": [
        "Quantum tunneling in 2D Materials",
        "A Review of Thermal Conductivity in Nanostructures",
        "Introduction to Computational Physics"
    ],
    "Journal": ["Nature Physics", "PRL", "Journal of Open Source Software"]
}
df = pd.DataFrame(data)
st.table(df)

st.success("Website is running successfully!")