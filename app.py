import streamlit as st
import pandas as pd
import numpy as np

# Displaying text content
st.title("My first Streamlit App")
st.write("Helloo Radhuu")
st.text("Let's Start")

#Creating Charts using Pandas & Numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

# Sidebar,Image & Video
st.sidebar.title("Navigation")
st.image("https://www.birdlife.org/wp-content/uploads/2021/03/Wandering_Albatross_MZPHOTO.CZ_Shutterstock-edited-1.jpg",caption ="The albatross is a large ocean bird famous for its long wingspan and powerful gliding flight.")
st.video("https://www.youtube.com/watch?v=D0D4Pa22iG0&pp=ygUJc3RyZWFtbGl0")

# File Upload (csv)
upload_file = st.file_uploader("Upload a CSV file", type='csv')

if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)

# Taking User Input 
name=st.text_input("Enter Name : ")
if st.button("Welcome"):
    st.success(f"Hello,{name}")

# Text & Markdown Formatting
st.header("This is a header")
st.subheader("This is a subheader")

st.markdown("**Bold**,*Italic*,'Code',[Link](https://streamlit.io)")
st.code("for i in range(S): print(i)",language="python")

st.text_input("What is Your Name?")
st.text_area("write something....")
st.number_input("Pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("Select a fruit",["Apple","Watermelon","Mango"])
st.multiselect("Choose Toopings",["Cheese","Chilli flakes","Olives"])
st.radio("Pick One",["Option A","Option B"])
st.checkbox("I agree to the terms")

# Matplotlib Integration

import matplotlib.pyplot as plt

fig,ax=plt.subplots()
ax.plot([1,2,3],[1,4,9])

st.pyplot(fig)