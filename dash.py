import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import time
import numpy as np
import seaborn as sns



data = pd.read_csv('bank.csv')
st.set_page_config(page_title='Bank Data Analysis', page_icon=':bank:', layout='wide')

st.title('Real Time Bank Data Analysis Dashboard')

#filtre sur job

job_filter = st.selectbox("Select a job", data.job.unique())

#espace dedie pour le selecteur
data = data[data.job == job_filter]

#Creation des indicateurs
avg_age = np.mean(data.age)
count_married = data.marital.value_counts()['married']
balance = np.mean(data['balance'])

kpi1,kpi2,kpi3 = st.columns(3)

kpi1.metric('Average Age', round(avg_age),delta=round(avg_age))
kpi2.metric('Married Count 💍', count_married, delta = round(count_married))
kpi3.metric('Average Balance', round(balance,2),delta=round(balance))

#graphiques
col1,col2 = st.columns(2)

with col1:
    fig1 = plt.figure()
    sns.barplot(data=data, x='marital', y='age',palette='muted')
    st.pyplot(fig1)

with col2:
    fig2 = plt.figure()
    sns.histplot(data=data, x='age')
    st.pyplot(fig2)


st.markdown("### Detailed Data view")
st.dataframe(data)
time.sleep(5)


