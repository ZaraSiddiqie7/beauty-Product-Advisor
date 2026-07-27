import streamlit as st
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer

st.set_page_config(page_title="Beauty Product Advisor", page_icon="💄")
st.title("💄 Beauty Product Advisor Chatbot")

@st.cache_data
def load_data():
    df = pd.read_csv("cosmetics.csv")
    df = df.dropna(subset=["Ingredients", "Label", "Name", "Brand"]).reset_index(drop=True)
    return df

df = load_data()

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["Ingredients"])

def parse_query(user_input):
    text = user_input.lower()
    skin_types = ["oily", "dry", "combination", "sensitive", "normal"]
    detected_skin = next((s for s in skin_types if s in text), None)
    categories = df["Label"].str.lower().unique()
    detected_category = next((c for c in categories if c in text), None)
    price_match = re.search(r"under\s*(\d+)|below\s*(\d+)|less than\s*(\d+)", text)
    max_price = int(next(g for g in price_match.groups() if g)) if price_match else None
    return detected_skin, detected_category, max_price

def recommend_products(skin_type, category, max_price=None, top_n=5):
    if not skin_type:
        return None
    filtered = df[df[skin_type.capitalize()] == 1]
    if category:
        filtered = filtered[filtered["Label"].str.lower() == category.lower()]
    if max_price:
        filtered = filtered[filtered["Price"] <= max_price]
    if filtered.empty:
        return None
    return filtered.sort_values(by="Rank", ascending=False).head(top_n)[["Brand", "Name", "Label", "Price", "Rank"]]

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Tell me your skin type and what you're looking for...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    skin, category, price = parse_query(user_input)
    result = recommend_products(skin, category, price)

    with st.chat_message("assistant"):
        if result is not None:
            st.write("Here are some products you might like:")
            st.dataframe(result)
            reply = "Shared recommendations."
        else:
            reply = "I couldn't find a match — could you tell me your skin type (oily/dry/combination/sensitive/normal)?"
            st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})