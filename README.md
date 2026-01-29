# ⚡ AI News Summarizer (TextRank Implementation)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![Status](https://img.shields.io/badge/Status-Completed-success)

A web-based application to summarize long news articles into concise bullet points using the **TextRank Algorithm**. This project demonstrates the implementation of **Extractive Summarization** using Python.

## 📸 Demo Preview

## 🚀 Features

- **Extractive Summarization:** Uses Graph-based TextRank algorithm (similar to Google PageRank) to identify the most important sentences without altering the facts (Zero Hallucination).
- **Dual Input System:** Separate fields for Title and Article Body for better context processing.
- **Adjustable Length:** Users can control the summary length (number of sentences) via a sidebar slider.
- **Efficiency Stats:** Calculates and displays the reduction percentage (e.g., "Reading time saved: 70%").
- **Responsive UI:** Built with Streamlit, featuring an auto-expanded sidebar and clean layout.

## 🛠️ Tech Stack

- **Language:** Python
- **Frontend:** [Streamlit](https://streamlit.io/)
- **NLP Engine:** [Sumy](https://github.com/miso-belica/sumy)
- **Tokenizer:** [NLTK](https://www.nltk.org/)

## ⚙️ Algorithms Explained

This application utilizes **TextRank**, an unsupervised algorithm for automatic summarization.

1.  **Tokenization:** Breaking down the text into sentences.
2.  **Similarity Matrix:** Calculating the similarity between sentences based on word overlaps.
3.  **Graph Ranking:** Treating sentences as nodes in a graph. Sentences that are "central" to the topic get higher scores.
4.  **Selection:** The top $N$ sentences are selected and reordered chronologically to form the summary.

## 💻 Installation & Usage

1.  **Clone the repository:**

    ```bash
    git clone [https://github.com/amirulfathoni/news-summ.git](https://github.com/amirulfathoni/news-summ.git)
    cd news-summarizer
    ```

2.  **Create a Virtual Environment (Optional but Recommended):**

    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # Mac/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

    _(Note: This app requires `nltk` data. The code automatically handles the download of `punkt` and `punkt_tab` tokenizers)._

4.  **Run the App:**
    ```bash
    streamlit run app_textrank.py
    ```

## 📂 Project Structure

# Main application

├── app_textrank.py

# File

├── requirements.txt

# List of dependencies

├── README.md

# Documentation

└── assets/

# Images/Screenshots

## 🤝 Contribution

Feel free to open issues or submit pull requests if you have suggestions for improvements.

---

_Created by [Amirul] - 2026_
