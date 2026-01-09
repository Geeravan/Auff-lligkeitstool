import streamlit as st

from kontrollen import (
    sodCheck,
    identityCheck,
    inactiveAccounts,
    kontrolle4,
    kontrolle5
)

APPS = {
    "SoD-Ex-Ante Konflikte": sodCheck,
    "Doppelte Identitäten": identityCheck,
    "Inaktive Accounts": inactiveAccounts,
    "TBD": kontrolle4,
    "TBD2": kontrolle5,
}

st.set_page_config(page_title="Control Center", layout="wide")

st.title("Kontrollübersicht")

if "current_app" not in st.session_state:
    st.session_state.current_app = None

st.divider()

# Tabelle
# 4 Spalten
cols = st.columns(4)

for i, (name, module) in enumerate(APPS.items()):
    with cols[i % 4]:
        if st.button(name, use_container_width=True):
            st.session_state.current_app = module

st.divider()

# einzelne Kontrollen zeigen lassen
if st.session_state.current_app:
    st.session_state.current_app.run()
else:
    st.info("Bitte eine Kontrolle auswählen")
    st.metric(label="Offene Auffälligkeiten gesamt", value=12, delta=-2)