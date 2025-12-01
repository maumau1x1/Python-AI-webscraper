import streamlit as st
from scrape import scrape_website, split_dom_content, clean_body_content, extract_body_content
from parse import parse_with_gemini

st.title("AI Web Scraper")

url = st.text_input("Enter the URL")
if st.button("Scrape"):
    result = scrape_website(url)

    body_content = extract_body_content(result)
    clean_content = clean_body_content(body_content)

    st.session_state.dom_content = body_content
    
    with st.expander("View DOM Content"):
        st.text_area("DOM Content", clean_content, height=300) 
    
    split_content = split_dom_content(clean_content)
    st.session_state.split_content = split_content

if "dom_content" in st.session_state:
    parse_description = st.text_area("Describe what to parse?")
    
    if st.button("Parse content"):
        if parse_description:
            st.write("Parsing content...")
            
            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_gemini(dom_chunks, parse_description)
            st.write(result)