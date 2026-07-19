import numpy as np
import streamlit as st

from model import predict,metrices,train_model
st.set_page_config(page_title='Spam email detector',page_icon='📧',layout="wide")

    
st.title("Spam Email Detector")
st.caption("Enter an email message to check whether it is Spam or Ham ")


left,right = st.columns([3,2],gap='large')
with left:
    st.subheader('Email Text')
    email = st.text_area(key= 'email',label = 'Email Text',height = 300,placeholder='Paste your Email here.......')
    st.subheader("OR",text_alignment='center')
    file =st.file_uploader('Enter text file of email:',type='txt')
    if file is not None:
        text = file.read().decode('utf-8')
    else: 
        text = None
    c1,c2 = st.columns(2)
    with c1:
        pred = st.button("Predict",use_container_width=True)
    with c2: 
        clear = st.button("Clear",use_container_width=True)
    train = st.button("Train Model",use_container_width=True)
    
with right:
    st.subheader("Model Info: ")
    if metrices():
        accuracy,precision,recall,f1_score = metrices()
        st.metric("Accuracy",f"{np.round(accuracy*100,2)}%")
        st.metric("Precision",f"{np.round(precision*100,2)}%")
        st.metric("Recall",f"{np.round(recall*100,2)}%")
        st.metric("F1 Score",f"{np.round(f1_score*100,2)}%")
    else:
        st.info("Please Train Model To See Model info and Refresh the Page")
    
if pred:
    st.divider()
    if not email and not text:
        st.error("Please Enter Input Text or Upload File!")
    elif email and text:
        st.error("Please Input Text or Upload File At Once Not Both !!")
    
    else:
        predicted,confidence = predict(email or text)
        st.success(f"Prediction : {predicted}")
        st.progress(int(confidence)) 
        st.write(f"Confidence:{int(confidence)}")
if train:
    train_model()
    st.success("Model Trained Successfully")

