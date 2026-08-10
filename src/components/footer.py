import streamlit as st
from datetime import datetime


def footer_home():

    year = datetime.now().year

    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-top:3rem;
            padding-top:1.2rem;
            border-top: 1px solid rgba(224, 227, 255, 0.25);
        ">
            <p style="
                color:#E0E3FF;
                font-family:'Outfit', sans-serif;
                font-size:0.8rem;
                opacity:0.8;
                margin:0;
                text-align:center;
                letter-spacing:0.3px;
            ">
                SnapClass &nbsp;&#8226;&nbsp; &copy; {year} &nbsp;&#8226;&nbsp; All rights reserved
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    
def footer_dashboard():
    
    year = datetime.now().year

    st.markdown(f"""
        <div style="
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            margin-top:3rem;
            padding-top:1.2rem;        ">
            <p style="
                color:black;
                font-family:'Outfit', sans-serif;
                font-size:0.8rem;
                opacity:0.8;
                margin:0;
                text-align:center;
                letter-spacing:0.3px;
            ">
                SnapClass &nbsp;&#8226;&nbsp; &copy; {year} &nbsp;&#8226;&nbsp; All rights reserved
            </p>
        </div>
    """, unsafe_allow_html=True)