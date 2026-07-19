import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import precision_score,recall_score,accuracy_score,f1_score
from sklearn.naive_bayes import MultinomialNB

def preprocess():
    #Extract
    data  = pd.read_csv('dataset/dataset.csv')
    df = pd.DataFrame(data)

    #Transform

    #print(df.head())
    #print(df.info())
    #print(df.describe())
    #print(df.isnull().sum())
    #print(df.shape)
    #print(df['Category'].value_counts())
    y = df['spam']
    X = df['text']
    X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)
    return X_train,X_test,y_train,y_test

def train_model():
    tfid = TfidfVectorizer(stop_words='english')
    X_train,X_test,y_train,y_test = preprocess()
    X_train = tfid.fit_transform(X_train)
    with open('vectorizer.pkl','wb') as file:
        pickle.dump(tfid,file)
    model = MultinomialNB(alpha = 0.1)
    model.fit(X_train,y_train)
    with open('model.pkl','wb') as file:
        pickle.dump(model,file)


def metrices():
    try:
        X_train,X_test,y_train,y_test = preprocess()
        with open('model.pkl','rb') as file:
            model = pickle.load(file)
        with open('vectorizer.pkl','rb') as f:
            tfid = pickle.load(f)
        X_test = tfid.transform(X_test)
        pred = model.predict(X_test)
        accuracy =accuracy_score(y_test,pred)
        precision = precision_score(y_test,pred)
        recall = recall_score(y_test,pred)
        f1 = f1_score(y_test,pred)
        return accuracy,precision,recall,f1
    except:
        return None

def predict(msg):
    with open('model.pkl','rb') as file:
        model = pickle.load(file)
    with open('vectorizer.pkl','rb') as f:
        tfid = pickle.load(f)
    vectorized = tfid.transform([msg])
    pred= model.predict_proba(vectorized)
    if pred[0][0] < 0.5:
        return "Spam",np.round(pred[0][1]*100)
    else:
        return "Ham",np.round(pred[0][0]*100)
