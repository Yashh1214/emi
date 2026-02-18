import streamlit as st
st.header("EMI calculator")
p=st.number_input("Enter principal:")
t=st.number_input("Enter Tenure:")
r=st.number_input("Rate of interest:")
if st.button("EMI"):
    amount=p+(p*t*r/100)
    monthly_emi=amount/(t*12)
    st.write(f'Your monthly emi is: {monthly_emi}')