import streamlit as st
import pickle
import string

# Load trained objects
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
mapping = pickle.load(open("mapping.pkl", "rb"))