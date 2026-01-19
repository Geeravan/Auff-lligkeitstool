import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime


class InactiveAccounts:
    def __init__(self):
        self.data = None
        self.anomalies = None

    def load_data(self, uploaded_file):
        if uploaded_file is not None:
            try:
                # Automatisches Erkennen von CSV oder Excel
                if uploaded_file.name.endswith('.csv'):
                    self.data = pd.read_csv(uploaded_file)
                else:
                    self.data = pd.read_excel(uploaded_file)

                # Datumsspalten konvertieren
                date_columns = ['Letzte_login', 'Letzte_passwort_aendern']
                for col in date_columns:
                    if col in self.data.columns:
                        self.data[col] = pd.to_datetime(self.data[col])

                st.success(f"Datei '{uploaded_file.name}' erfolgreich geladen!")
            except Exception as e:
                st.error(f"Fehler beim Laden: {e}")

    def runControl(self):
        st.header("Analyse: Inaktive Accounts & Passwort-Compliance")

        uploaded_file = st.file_uploader("Mock-Daten hochladen", type=["xlsx", "csv"])
        self.load_data(uploaded_file)

        if self.data is not None:
            # 1. Parameter in der Sidebar
            st.sidebar.header("Prüfparameter")
            login_threshold = st.sidebar.slider("Inaktivität Login (Tage)", 30, 365, 90)
            pw_threshold = st.sidebar.slider("Max. Passwort-Alter (Tage)", 30, 730, 180)

            now = datetime.now()
            limit_login = now - pd.Timedelta(days=login_threshold)
            limit_pw = now - pd.Timedelta(days=pw_threshold)

            # 2. Logik zur Identifizierung
            inaktive_login = self.data['Letzte_login'] < limit_login
            veraltete_pw = self.data['Letzte_passwort_aendern'] < limit_pw

            # Status-Spalte für die Diagramme erstellen
            # Wir definieren hier eine feste Reihenfolge für die Farben
            self.data['Status'] = 'OK'
            self.data.loc[inaktive_login, 'Status'] = 'Login Inaktiv'
            self.data.loc[veraltete_pw, 'Status'] = 'Passwort Veraltet'
            self.data.loc[inaktive_login & veraltete_pw, 'Status'] = 'Kritisch (Beides)'

            self.anomalies = self.data[self.data['Status'] != 'OK'].copy()

            # Farbschema definieren
            color_map = {
                'OK': '#2ecc71',
                'Login Inaktiv': '#f1c40f',
                'Passwort Veraltet': '#e67e22',
                'Kritisch (Beides)': '#e74c3c'
            }

            # 3. Tabs erstellen
            tab1, tab2 = st.tabs(["📋 Detail-Liste", "📊 Diagramm-Übersicht"])

            with tab1:
                # Metriken oben anzeigen
                col1, col2, col3 = st.columns(3)
                col1.metric("Accounts Gesamt", len(self.data))
                col2.metric("Auffälligkeiten", len(self.anomalies), delta_color="inverse")
                col3.metric("Fehlende Verantwortliche", self.data['verantwortlicher_email'].isna().sum())

                st.divider()
                if not self.anomalies.empty:
                    st.warning(f"Gefundene Auffälligkeiten: {len(self.anomalies)}")
                    # Wir zeigen nur die wichtigsten Spalten an
                    display_cols = ['id', 'Display_name', 'Letzte_login', 'Letzte_passwort_aendern', 'Status',
                                    'verantwortlicher_email']
                    st.dataframe(self.anomalies[display_cols], use_container_width=True)
                else:
                    st.success("Alle Accounts entsprechen den Richtlinien.")

            with tab2:
                st.subheader("Visuelle Auswertung")

                c1, c2 = st.columns(2)

                with c1:
                    # Diagramm 1: Verteilung des Status (Pie Chart)
                    fig_status = px.pie(
                        self.data,
                        names='Status',
                        title="Verhältnis der Account-Zustände",
                        color='Status',
                        color_discrete_map=color_map
                    )
                    st.plotly_chart(fig_status, use_container_width=True)

                with c2:
                    # Diagramm 2: Zeitlicher Verlauf der letzten Logins
                    fig_hist = px.histogram(
                        self.data,
                        x='Letzte_login',
                        title="Zeitliche Verteilung der letzten Logins",
                        color='Status',
                        color_discrete_map=color_map,
                        nbins=15
                    )

                    # Alternative zu add_vline, um den TypeError zu umgehen:
                    # Wir fügen eine Linie als "Shape" hinzu.
                    fig_hist.add_shape(
                        type="line",
                        x0=limit_login, x1=limit_login,
                        y0=0, y1=1,
                        yref="paper",  # Linie geht von ganz unten nach ganz oben
                        line=dict(color="Red", width=2, dash="dash")
                    )

                    # Text-Annotation separat hinzufügen
                    fig_hist.add_annotation(
                        x=limit_login,
                        y=1,
                        yref="paper",
                        text="Grenzwert",
                        showarrow=False,
                        yshift=10,
                        font=dict(color="Red")
                    )

                    st.plotly_chart(fig_hist, use_container_width=True)

                # Diagramm 3: Wer ist verantwortlich? (Bar Chart)
                st.divider()
                st.subheader("Analyse nach Verantwortlichkeit")
                if not self.anomalies.empty:
                    # Zählen der Auffälligkeiten pro Verantwortlichem
                    resp_counts = self.anomalies['verantwortlicher_email'].fillna(
                        'Nicht zugewiesen').value_counts().reset_index()
                    resp_counts.columns = ['E-Mail', 'Anzahl']

                    fig_resp = px.bar(
                        resp_counts,
                        x='E-Mail',
                        y='Anzahl',
                        title="Auffälligkeiten pro Verantwortlichem",
                        color='Anzahl',
                        color_continuous_scale='Reds'
                    )
                    st.plotly_chart(fig_resp, use_container_width=True)
                else:
                    st.info("Keine Auffälligkeiten für Verantwortlichen-Analyse vorhanden.")