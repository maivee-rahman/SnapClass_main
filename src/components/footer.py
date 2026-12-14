import streamlit as st


def _render_footer(text_color):

    github_url = "https://github.com/maivee-rahman"
    linkedin_url = "https://www.linkedin.com/in/md-maivee-rahman-58b6a4358/"

    footer_html = (
        '<div style="margin-top:2rem; padding:15px 10px; '
        'display:flex; align-items:center; justify-content:center; '
        'gap:16px; flex-wrap:wrap;">'

        f'<span style="font-family:Outfit,sans-serif; '
        f'font-weight:bold; color:{text_color}; '
        f'-webkit-text-fill-color:{text_color};">'
        'Made with ❤️ by Maivee</span>'

        '<a href="' + github_url + '" target="_blank" '
        'rel="noopener noreferrer" title="GitHub" '
        'aria-label="GitHub" '
        'style="display:flex; align-items:center; justify-content:center; '
        'width:34px; height:34px; border-radius:50%; '
        'background:#24292F; text-decoration:none;">'

        '<svg viewBox="0 0 24 24" width="21" height="21" '
        'fill="white" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M12 0C5.37 0 0 5.37 0 12c0 5.3 3.44 9.8 8.21 11.39.6.11.82-.26.82-.58v-2.04c-3.34.73-4.04-1.42-4.04-1.42-.55-1.39-1.33-1.76-1.33-1.76-1.09-.75.08-.74.08-.74 1.2.08 1.83 1.23 1.83 1.23 1.07 1.83 2.81 1.3 3.49.99.11-.78.42-1.3.76-1.6-2.67-.3-5.47-1.34-5.47-5.95 0-1.31.47-2.38 1.24-3.22-.12-.3-.54-1.52.12-3.18 0 0 1.01-.32 3.3 1.23a11.5 11.5 0 0 1 6 0c2.29-1.55 3.3-1.23 3.3-1.23.65 1.66.24 2.88.12 3.18.77.84 1.23 1.91 1.23 3.22 0 4.62-2.81 5.63-5.49 5.93.43.37.82 1.1.82 2.22v3.29c0 .32.22.69.83.57A12 12 0 0 0 12 0z"/>'
        '</svg></a>'

        '<a href="' + linkedin_url + '" target="_blank" '
        'rel="noopener noreferrer" title="LinkedIn" '
        'aria-label="LinkedIn" '
        'style="display:flex; align-items:center; justify-content:center; '
        'width:34px; height:34px; border-radius:50%; '
        'background:#0A66C2; text-decoration:none;">'

        '<svg viewBox="0 0 24 24" width="21" height="21" '
        'fill="white" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.13 1.45-2.13 2.94v5.67H9.35V9h3.42v1.56h.05c.47-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.12 2.06 2.06 0 0 1 0 4.12zM7.12 20.45H3.56V9h3.56v11.45zM22.23 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.21 0 22.23 0z"/>'
        '</svg></a>'

        '</div>'
    )

    st.markdown(footer_html, unsafe_allow_html=True)


def footer_home():
    _render_footer("#FFFFFF")


def footer_dashboard():
    _render_footer("#333333")
