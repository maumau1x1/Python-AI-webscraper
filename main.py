import streamlit as st
from scrape import scrape_website, split_dom_content, clean_body_content, extract_body_content
from parse import parse_with_gemini

# Page configuration
st.set_page_config(page_title="AI Web Scraper", page_icon="🕷️", layout="centered")

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #0e1117;
        color: #fafafa;
    }
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        border: none;
        border-radius: 5px;
        padding: 0.5rem 1rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #ff3333;
        color: white;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .stTextArea>div>div>textarea {
        border-radius: 5px;
    }
    .stExpander {
        border: 1px solid #333;
        border-radius: 5px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🕷️ AI Web Scraper")
st.markdown("### Scrape and parse web content using Gemini AI")

url = st.text_input("Enter the Website URL", placeholder="https://example.com")

if st.button("Scrape Website"):
    if url:
        st.write("Scraping website...")
        result = scrape_website(url)
        
        if result:
            body_content = extract_body_content(result)
            clean_content = clean_body_content(body_content)

            st.session_state.dom_content = body_content
            
            with st.expander("View DOM Content"):
                st.text_area("DOM Content", clean_content, height=300) 
            
            split_content = split_dom_content(clean_content)
            st.session_state.split_content = split_content
            st.success("Scraping completed!")
        else:
            st.error("Failed to scrape the website.")
    else:
        st.warning("Please enter a URL.")

if "dom_content" in st.session_state:
    st.markdown("---")
    st.subheader("Parse Content")
    parse_description = st.text_area("Describe what you want to extract?", placeholder="e.g., Extract all product names and prices.")
    
    if st.button("Parse Content"):
        if parse_description:
            st.write("Parsing content with Gemini...")
            
            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_gemini(dom_chunks, parse_description)
            st.markdown("### Results")
            st.write(result)
            st.success("Parsing completed!")
        else:
            st.warning("Please describe what to parse.")