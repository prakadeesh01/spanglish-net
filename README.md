---
title: SpanGlishNet
emoji: 🌐
colorFrom: pink
colorTo: yellow
sdk: streamlit
sdk_version: "1.32.0"
app_file: app.py
pinned: false
---

<p align="center">
  <img src="img/image3.jpeg" alt="SpanGlishNet Banner" style="max-width:100%;" />
</p>

# 🌐 SpanGlishNet

**Bidirectional Neural Machine Translation (English ↔ Spanish) using Hugging Face Transformers**

---

## 📌 Overview

SpanGlishNet is a bilingual neural machine translation (NMT) project designed to evaluate and deploy state-of-the-art translation models for English ↔ Spanish translation.

This project:

- Benchmarks top Hugging Face models on the OPUS-100 dataset
- Uses standard evaluation metrics: BLEU, METEOR, and chrF
- Selects the best-performing model for deployment
- Powers an interactive web app for live translation

---

## 🚀 Try the App

<p>
  🔗 <strong>Live App</strong>: 
  <a href="https://huggingface.co/spaces/pragi007/SpanGlishNet">
    <img src="https://img.shields.io/badge/🤗%20HuggingFace-SpanGlishNet-blue" style="vertical-align: middle; margin-left: 6px;" />
  </a>
  <em>(click badge)</em>
</p>



---

## 🧠 Models Evaluated

- `Helsinki-NLP/opus-mt-en-es`
- `facebook/mbart-large-50-many-to-many-mmt`
- `facebook/nllb-200-distilled-600M`
- `facebook/m2m100_418M`
- `google/mt5-small`.

Evaluation is done on the OPUS-100 `en-es` test set using metrics computed from the `evaluate` library.

---

## 📊 Evaluation Metrics

We compute:

- **BLEU** — Bilingual Evaluation Understudy
- **METEOR** — Precision/Recall-based metric using synonymy
- **chrF** — Character n-gram F-score

Each model is scored and ranked based on average performance across metrics.

---

## 🧩 Folder Structure

```plaintext
spanglish-net/
│
├── img/
│   ├── bg4.jpg
│   ├── logo1.png
│   └── image3.jpeg
│
├── app.py                # Streamlit web app
├── nmt-en-es.ipynb       # Model evaluation and comparison notebook
├── requirements.txt
├── LICENSE
└── README.md
```

---
## 📝 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙌 Acknowledgments

- [🤗 Hugging Face Transformers](https://github.com/huggingface/transformers) – Pretrained models and training utilities  
- [🤗 Hugging Face Datasets](https://github.com/huggingface/datasets) – Easy access to translation datasets  
- [🤗 Hugging Face Evaluate](https://github.com/huggingface/evaluate) – Metric evaluation framework  
- [OPUS-100 Corpus](http://opus.nlpl.eu/OPUS-100.php) – Bilingual parallel corpora used for training/evaluation  
- [Streamlit](https://streamlit.io/) – Framework for building the web UI
