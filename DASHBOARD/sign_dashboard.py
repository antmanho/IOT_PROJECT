import streamlit as st
import numpy as np
import pandas as pd
import time # to simulate real time data
import plotly.express as px # interactive charts

st.set_page_config(
    page_title = 'Score & Wiki Sign Gloves',  # important pour le référencement sur Google quand on hébergera l'app
    page_icon = '✅',
    layout = 'wide'
)

@st.cache_data
def get_data(data) -> pd.DataFrame:
    return pd.read_csv(data+'.csv')

dfscore = get_data('DASHBOARD/highscore')
dfu = get_data('DASHBOARD/lettre')
st.title("Score & Wiki Sign Gloves")

st.dataframe(dfscore) # print

#variable based on all datas
Id = dfu['Id']
Lettre = dfu['lettre']
Input = dfu['Input']


# top-level filters
# defines a graphical widget to select a working status from those available
# in the dataset
letter_filter = st.selectbox("Barre de recherche", pd.unique(dfu["lettre"]))


# Then we filter the dataframe based on this choice
df = dfu[(dfu["lettre"] == letter_filter)]


# Prints the first lines of the filtered dataframe

st.dataframe(df) # print

# Prints image of the letter filter
st.image('DASHBOARD/lettre/'+str(df["lettre"].values[0])+'.jpg')