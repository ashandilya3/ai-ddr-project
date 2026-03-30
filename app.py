import streamlit as st
from utils import extract_text, generate_ddr

st.set_page_config(page_title="AI DDR Generator", layout="centered")

st.title("🏗️ AI DDR Report Generator")
st.markdown("Generate professional diagnostic reports using AI")

inspection_file = st.file_uploader("📄 Upload Inspection Report", type="pdf")
thermal_file = st.file_uploader("🌡️ Upload Thermal Report", type="pdf")

if inspection_file and thermal_file:

    if st.button("🚀 Generate DDR Report"):
        with st.spinner("Analyzing reports... Please wait ⏳"):
            
            inspection_text = extract_text(inspection_file)
            thermal_text = extract_text(thermal_file)

            result = generate_ddr(inspection_text, thermal_text)

            st.success("✅ DDR Report Generated Successfully!")
            
            st.subheader("📑 Generated Report")
            st.write(result)

            # 🔥 Download button
            st.download_button(
                label="📥 Download Report as TXT",
                data=result,
                file_name="DDR_Report.txt",
                mime="text/plain"
            )