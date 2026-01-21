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

        query = "SELECT * FROM ComplianceTool.SoDCheck.vSodCheck"
        df = pd.read_sql(query, con=conn)

        st.dataframe(
            df,
            use_container_width=True,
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


