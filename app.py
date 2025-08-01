import streamlit as st
from transformers import MarianMTModel, MarianTokenizer
import base64

# === IMAGE SETUP ===
def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# Image paths
logo_base64 = get_base64_image(r"D:\AI-ML\ML_DIRECTORY\ML_prep\SpanGlishNet\img\logo1.png")
bg_base64 = get_base64_image(r"D:\AI-ML\ML_DIRECTORY\ML_prep\SpanGlishNet\img\bg4.jpg")

# === BACKGROUND + UI STYLING ===
st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{bg_base64}");
        background-size: 95%;
        background-repeat: no-repeat;
        background-position: center;
        background-attachment: fixed;
    }}

    html, body, [class^="css"] {{
        color: #ff4500;  /* Orangish red */
    }}

    label, .stRadio > div > label, .stTextArea > label, .stTextInput > label, .stMarkdown h1 {{
        color: #ff4500 !important;
        font-weight: 700;
    }}

    .stTextInput > div > input,
    .stTextArea textarea {{
        background-color: #3375AB; /* grey */
        color: black;
        border: 2px solid #888;
        font-weight: bold;
    }}

    .stButton button {{
        background-color: #32CD32; /* steel blue */
        color: white;
        border: none;
        font-weight: bold;
        box-shadow: 0 0 5px #4682b4;
    }}

    .stButton button:hover {{
        background-color: #5a9bd5;
        box-shadow: 0 0 10px #5a9bd5;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# === HEADER ===
st.markdown(
    f"""
    <div style="display: flex; align-items: center; gap: 1rem; justify-content: center; margin-bottom: 2rem;">
        <img src="data:image/png;base64,{logo_base64}" width="60" height="60"/>
        <h1 style="color: #ff4500;">SpanGlish Translator</h1>
    </div>
    """,
    unsafe_allow_html=True
)

# === MODEL LOADING ===
@st.cache_resource
def load_models():
    en_to_es_model = MarianMTModel.from_pretrained("Helsinki-NLP/opus-mt-en-es")
    en_to_es_tokenizer = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-es")
    es_to_en_model = MarianMTModel.from_pretrained("Helsinki-NLP/opus-mt-es-en")
    es_to_en_tokenizer = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-es-en")
    return en_to_es_model, en_to_es_tokenizer, es_to_en_model, es_to_en_tokenizer

en_to_es_model, en_to_es_tokenizer, es_to_en_model, es_to_en_tokenizer = load_models()

# === TRANSLATION FUNCTION ===
def translate(text, reverse=False):
    model, tokenizer = (es_to_en_model, es_to_en_tokenizer) if reverse else (en_to_es_model, en_to_es_tokenizer)
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    outputs = model.generate(**inputs, max_length=100)
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# === UI ===
direction = st.radio("Translation Direction", ("English ➜ Spanish", "Spanish ➜ English"))
text_input = st.text_area("Enter text to translate", height=150)

if st.button("Translate"):
    reverse = direction == "Spanish ➜ English"
    if text_input.strip():
        translation = translate(text_input.strip(), reverse=reverse)
        st.success(translation)
    else:
        st.warning("Please enter some text.")
