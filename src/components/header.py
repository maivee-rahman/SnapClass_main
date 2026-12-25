
import streamlit as st



def header_home():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    html = (
        '<div style="display:flex; flex-direction:column; '
        'align-items:center; justify-content:center; '
        'margin-bottom:30px; margin-top:30px;">'

        f'<img src="{logo_url}" style="height:100px; display:block;">'

        '<div id="snapclass-home-brand" '
        'style="font-family:Climate Crisis,sans-serif; '
        'font-size:3.5rem; line-height:1.1; text-align:center; margin:0;">'

        'SNAP<br>CLASS'

        '</div>'
        '</div>'
    )

    st.markdown(html, unsafe_allow_html=True)


def header_dashboard():

    logo_url = "https://i.ibb.co/YTYGn5qV/logo.png"

    html = (
        '<div style="display:flex; align-items:center; '
        'justify-content:center; gap:10px;">'

        f'<img src="{logo_url}" style="height:85px; display:block;">'

        '<div id="snapclass-dashboard-brand">'
        'SNAP<br>CLASS'
        '</div>'

        '</div>'
    )

    st.markdown(html, unsafe_allow_html=True)