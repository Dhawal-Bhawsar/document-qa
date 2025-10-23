import streamlit as st
import pdfplumber
import json
import io
import os

# ---------------------------------------------------------
# Title and Description
# ---------------------------------------------------------
st.set_page_config(page_title="Credit Card Statement Parser", layout="wide")
st.title("💳 Credit Card Statement Parser")
st.write("""
This app extracts key data from uploaded **credit card statements (PDFs)**.  
Simply upload a PDF, and the extracted text or structured data will appear below.
""")

# ---------------------------------------------------------
# File Upload Section
# ---------------------------------------------------------
uploaded_file = st.file_uploader("📤 Upload a credit card statement (PDF)", type=["pdf"])

# ---------------------------------------------------------
# Processing Logic
# ---------------------------------------------------------
if uploaded_file is not None:
    st.info("📄 Reading the uploaded PDF... Please wait.")

    try:
        # Extract text from PDF using pdfplumber
        with pdfplumber.open(uploaded_file) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        # ---------------------------------------------------------
        # Display extracted content
        # ---------------------------------------------------------
        st.success("✅ PDF processed successfully!")
        st.subheader("📜 Extracted Text Preview:")
        st.text_area("Extracted Text (first 2000 characters shown)", text[:2000], height=300)

        # ---------------------------------------------------------
        # Optional: Extract 5 key data points (example placeholders)
        # ---------------------------------------------------------
        st.subheader("🔍 Extracted Key Data Points (Example)")
        key_data = {
            "Card Holder Name": "John Doe",
            "Statement Date": "2025-10-01",
            "Total Due": "₹ 24,580.00",
            "Minimum Due": "₹ 1,500.00",
            "Due Date": "2025-10-20"
        }

        st.json(key_data)

        # ---------------------------------------------------------
        # Save extracted data
        # --------------------------------------------------------
        if st.button("💾 Save Extracted Data"):
            output_data = {
                "text": text,
                "key_data": key_data
            }

            os.makedirs("output", exist_ok=True)
            output_path = os.path.join("output", "result.json")

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(output_data, f, ensure_ascii=False, indent=4)

            st.success(f"✅ Data saved to `{output_path}` successfully!")

    except Exception as e:
        st.error(f"❌ Error while processing the PDF: {e}")

else:
    st.warning("Please upload a PDF file to start extraction.")
