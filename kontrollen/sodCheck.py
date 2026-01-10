from ComplianceControl import ComplianceControl
import streamlit as st
from core.ChartFactory import ChartFactory
import pandas as pd

class SodCheck(ComplianceControl):

    controlName = "Sod-Check"
    description = "Check if the sod check is present or missing"


    def __init__(self):
        super().__init__(f"{self.controlName}",f"{self.description}")

    def runControl(self):
        #Testdaten
        df = pd.DataFrame({
            "Priority": ["Hoch", "Medium", "Niedrig"],
            "Count": [5, 15, 20]
        }
        )

        ChartFactory.show_pie_chart(df, names_col="Priority", values_col="Count")

    def showControlDescription(self,controlName,description):
        st.write(f"**{controlName}**")
        st.write(f"{description}")

    def loadExcel(self,file):
        pass

    def printReport(self,results):
        pass

    def storeDB(self):
        pass


