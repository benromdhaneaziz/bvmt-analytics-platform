# 📈 Tunisian Stock Market (BVMT) Analytics Platform

A multi-page **Streamlit** web application for analyzing and predicting stock performance on the **Bourse des Valeurs Mobilières de Tunis (BVMT)**.

Built as part of a Data Science engineering project at **ESPRIT** — **Company Value** team project.

---

## 🚀 Features

| Module | Description |
|--------|-------------|
| 🏠 **Home / Dashboard** | Overview with navigation and market summary |
| 📊 **Cotation** | Historical stock price data per company |
| 💹 **Market Data Index** | TUNINDEX, TUNINDEX20 & sector indices analysis |
| 📈 **Market Data Index Analysis** | Advanced charts and trend analysis |
| 💰 **Dividend** | Dividend history and predictions using Prophet |
| ⚠️ **Risk Management** | Stock risk classification (Low / High) using AdaBoost |
| 🔮 **Price Prediction** | Up/Down price direction prediction by sector |
| 🧩 **Clustering** | DBSCAN + UMAP-based market clustering |
| 💬 **AI Chat** | RAG chatbot — upload a PDF, ask questions (LangChain + Llama2 + FAISS) |
| 📰 **Market Sentiment** | News scraping from Tunisie Numérique & BVMT |

---

## 🛠️ Tech Stack

- **Frontend / UI**: Streamlit, Plotly, streamlit-shadcn-ui
- **Machine Learning**: Scikit-learn (AdaBoost, KMeans, DBSCAN), Prophet, Gradient Boosting
- **Dimensionality Reduction**: UMAP
- **NLP / RAG**: LangChain, HuggingFace Embeddings, FAISS, Llama2 (Ollama)
- **Database**: MongoDB Atlas
- **Web Scraping**: Selenium (Chrome / Edge), BeautifulSoup
- **Data**: BVMT historical data (2016–2023), CSV + MongoDB collections

---

## ⚙️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/benromdhaneaziz/bvmt-analytics-platform.git
cd bvmt-analytics-platform
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

### 3. Configure environment variables
```bash
cp .env.example .env
# Edit .env and fill in your MONGODB_URI
```

### 4. Run the app
```bash
streamlit run HomePage.py
```

---

## 📁 Project Structure

```
├── HomePage.py           # Main entry point & navigation
├── Login.py              # Authentication (MongoDB + bcrypt)
├── app.py                # Price prediction module
├── clustering.py         # DBSCAN + UMAP clustering
├── risk.py               # Risk assessment (AdaBoost)
├── Scrape.py             # Web scraping utilities
├── pages_pi/             # Feature pages (Chat, Cotation, Dividend, ...)
├── scraping/             # Scraping scripts & CSV data
├── db_connection/        # MongoDB connection helper
├── Data/                 # ML models (.pkl, .joblib) & datasets
├── .env.example          # Environment variable template
└── requirements.txt      # Python dependencies
```

---

## 🔐 Security Note

Credentials are managed via a `.env` file (gitignored). Never commit your `.env` file.

---

## 👤 Author

**Mohamed Aziz Ben Romdhane** — [GitHub](https://github.com/benromdhaneaziz) · [LinkedIn](https://www.linkedin.com/in/mohamed-aziz-ben-romdhane-986110408/)
