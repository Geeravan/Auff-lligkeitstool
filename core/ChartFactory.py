import streamlit as st
import plotly.express as px

class ChartFactory:

    @staticmethod
    def show_pie_chart(data, names_col, values_col, title="Analyseergebnis"):
        """Erstellt ein einheitliches Pie-Chart."""
        fig = px.pie(
            data,
            values=values_col,
            names=names_col,
            title=title,
            hole=0.3,  # Macht ein Donut-Chart daraus, sieht moderner aus
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)

    @staticmethod
    def show_bar_chart(data, x_col, y_col, title="Details"):
        """Erstellt ein Balkendiagramm für Vergleiche."""
        fig = px.bar(data, x=x_col, y=y_col, title=title, template="minimal")
        st.plotly_chart(fig, use_container_width=True)