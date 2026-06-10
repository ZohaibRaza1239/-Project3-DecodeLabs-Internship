# 🤖 AI Recommendation Logic

**DecodeLabs Industrial Training Kit — Project 3 | Batch 2026**

A content-based filtering recommendation system built with TF-IDF vectorization and Cosine Similarity.

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🧠 Algorithm
- **TF-IDF** — weights skills by frequency and rarity
- **Cosine Similarity** — measures angular alignment of user vs role vectors
- **4-Step Pipeline** — Ingestion → Scoring → Sorting → Filtering

## 📁 Project Structure
```
ai_recommendation_logic/
├── app.py
├── recommender.py
├── requirements.txt
├── README.md
└── data/
    └── raw_skills.csv
```