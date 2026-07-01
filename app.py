
import streamlit as st
import pandas as pd
from transformer import process_ell

st.set_page_config(page_title="ELENA")

st.title("⚡ ELENA - ELL to ETAP Converter")

ell_file = st.file_uploader("Upload ELL Excel File", type=["xlsx", "xlsm", "xls"])

if ell_file:
    st.success("File uploaded successfully")

    df_dict = pd.read_excel(ell_file, sheet_name=None)
    sheet_names = list(df_dict.keys())

    st.write("Detected sheets:", sheet_names)

    # Auto detect LoadList
    load_sheet = None
    for s in sheet_names:
        if "load" in s.lower():
            load_sheet = s
            break

    if load_sheet:
        df = df_dict[load_sheet]
        st.subheader(f"Preview: {load_sheet}")
        st.dataframe(df.head(50))

        if st.button("Convert to ETAP"):
            output_file = process_ell(df)

            with open(output_file, "rb") as f:
                st.download_button(
                    label="Download ETAP File",
                    data=f,
                    file_name="ETAP_Output.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
    else:
        st.error("No LoadList sheet detected")
