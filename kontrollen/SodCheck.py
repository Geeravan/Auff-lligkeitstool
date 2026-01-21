from ComplianceControl import ComplianceControl
import streamlit as st
from core.ChartFactory import ChartFactory
import pandas as pd
from core.db_connector import connect_database
class SodCheck(ComplianceControl):

    controlName = "Sod-Check"
    description = "Check if the sod check is present or missing"



    def __init__(self):
        super().__init__(f"{self.controlName}",f"{self.description}")




    def runControl(self):
        conn = connect_database()

        query = "SELECT * FROM ComplianceTool.SoDCheck.Artikelkatalog"
        df = pd.read_sql(query, con=conn)

        st.title("Artikelkatalog")
        st.dataframe(
            df,
            use_container_width=True,
        )
        st.divider()

        st.title("PlanningIT")
        query2 =  "SELECT * FROM [ComplianceTool].[SoDCheck].[vSodMissing]"
        df2 = pd.read_sql(query2, con=conn)
        st.dataframe(df2, use_container_width=True)

        st.divider()

        query3 = "SELECT * FROM [ComplianceTool].[SoDCheck].[v_Interactive_UI]"
        df3 = pd.read_sql(query3, con=conn)

        # FIX: Sicherstellen, dass die Spalten da sind und keine NULL-Fehler verursachen
        for col in ['Status', 'Kommentar', 'Bearbeiter']:
            if col not in df3.columns:
                df3[col] = ""  # Erstellt die Spalte, falls sie in der View fehlt
            df3[col] = df3[col].fillna("")  # Ersetzt SQL NULL durch leeren Text

        # Layout: Button neben die Überschrift
        col_title, col_button = st.columns([3, 1])

        with col_title:
            st.subheader("SoD Bearbeitungstabelle")

        with col_button:
            save_btn = st.button("💾 Speichern", use_container_width=True)

        # 2. Den Editor mit festen Spalten-Definitionen anzeigen
        edited_df = st.data_editor(
            df3,
            use_container_width=True,
            hide_index=True,
            # WICHTIG: Alles außer Status und Kommentar sperren
            disabled=["Unique_SoD_ID", "ICTO", "Rolle", "SoD_Einwertung", "otV_Name", "email_otV"],
            column_config={
                "Status": st.column_config.SelectboxColumn(
                    options=["Offen", "erledigt", "Erinnerung gesendet", "in Klärung"],
                    width="medium",
                    required=True
                ),
                "Kommentar": st.column_config.TextColumn(width="large"),
                "Bearbeiter": st.column_config.TextColumn(width="medium")
            }
        )


        col1, col2, col3 = st.columns([1, 1, 2])
        #Testdaten
        dfcount = pd.DataFrame({
            "Priority": ["JAP", "High", "Medium", "Low"],
            "Count": [120, 50, 40, 20]
        }
        )

        dfpercent = pd.DataFrame({
            "SoD-Einwertung": ["Ja","Nein"],
            "Anzahl": [120, 50]
        })


        with col1:
            ChartFactory.show_pie_chart(dfcount, names_col="Priority", values_col="Count")

        with col2:
            ChartFactory.show_bar_chart(dfpercent, x_col="SoD-Einwertung", y_col="Anzahl")

    def showControlDescription(self,controlName,description):
        st.write(f"**{controlName}**")
        st.write(f"{description}")

    def loadExcel(self,file):
        pass

    def printReport(self,results):
        pass

    def storeDB(self):
        pass


