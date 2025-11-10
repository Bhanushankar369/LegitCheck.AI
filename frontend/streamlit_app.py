import streamlit as st
import requests

st.title("🔍 LegitCheck.AI - Company Legitimacy Checker")

company = st.text_input("Enter Company Name or Website: ")

if st.button("Check Company"):
    with st.spinner("Analyzing company legitimacy..."):
        response = requests.get(
            "http://localhost:8000/check_company", 
            params={"name": company}
        )
        
        if response.status_code == 200:
            data = response.json()
            score = data["legitimacy_score"]
            st.metric("Legitimacy Score", f"{score}/100")
            
            if score > 70:
                st.success("✅ Legitimate Company")
            elif score > 40:
                st.warning("⚠️ Possibly Risky")
            else:
                st.error("🚫 Likely Fake or Suspicious")