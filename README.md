# Beauty Product Advisor Chatbot

A conversational AI chatbot that recommends skincare and cosmetic
products based on your skin type, product category, and budget.

## About

Built using a content-based recommendation approach on the Kaggle
"Cosmetics Datasets" (1472 products across skin types: Oily, Dry,
Combination, Sensitive, Normal). Users chat naturally (e.g. "I have
oily skin and want a moisturizer under 200") and the app parses their
intent and returns matching product recommendations.

## Features

- Chat-style interface (Streamlit `st.chat_input`)
- Detects skin type, product category, and price ceiling from free text
- Ranks recommendations by product rating

## Tech Stack

- Python
- Streamlit
- pandas
- scikit-learn (TF-IDF on ingredients)

## Running Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Disclaimer

Student project for educational purposes only.