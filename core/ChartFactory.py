import streamlit as st
import plotly.express as px
import pandas as pd

class ChartFactory:



    @staticmethod
    def show_pie_chart(data, names_col, values_col, title="Results of Analyse"):
        fig = px.pie(
            data,
            values=values_col,
            names=names_col,
            title=title,
            hole=0.0,
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        st.plotly_chart(fig, use_container_width=True)

    @staticmethod
    def show_bar_chart(data, x_col, y_col, title="Details"):
        fig = px.bar(
            data,
            x=x_col,
            y=y_col,
            title=title,

            color=y_col,
            color_continuous_scale=px.colors.sequential.Reds
        )
        st.plotly_chart(fig, use_container_width=True)