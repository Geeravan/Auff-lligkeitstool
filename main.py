import streamlit as st
from kontrollen.SodCheck import SodCheck
from kontrollen.IdentityCheck import IdentityCheck
from kontrollen.InactiveAccounts import InactiveAccounts
from st_aggrid import AgGrid


# Dictionary of our controls
# defines which control is in usage right now
APPS = {
    "SoD-Ex-Ante Konflikte": SodCheck,
    "Doppelte Identitäten": IdentityCheck,
    "Inaktive Accounts": InactiveAccounts,
}

st.set_page_config(page_title="Control Center", layout="wide")

st.title("Kontrollübersicht")

# session state remembers which control is currently in use
if "current_app" not in st.session_state:
    st.session_state.current_app = None

st.divider()

# table with 4 columns
cols = st.columns(4)

for i, name in enumerate(APPS.keys()):
    with cols[i % 3]:
        # click on button to start control
        # ControlClass takes infromation from the dictionary
        if st.button(name, use_container_width=True):
            ControlClass = APPS[name]
            # Control Class Objekt is created and stored in session state
            #init wird ausgeführt
            st.session_state.current_app = ControlClass()

st.divider()

if st.session_state.current_app:
    st.session_state.current_app.runControl()
else:
    st.info("Bitte eine Kontrolle auswählen")
    st.metric(label="Offene Auffälligkeiten gesamt", value=12, delta=-2)