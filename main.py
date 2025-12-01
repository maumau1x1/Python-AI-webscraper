import streamlit as st
from scrape import scrape_website   

st.title("AI Web Scraper")

url = st.text_input("Enter the URL")
if st.button("Scrape"):
    result = scrape_website(url)
    print(result)