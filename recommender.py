"""
recommender.py
--------------
Project: AI Recommendation Logic — DecodeLabs Project 3
Algorithm: Content-Based Filtering via TF-IDF + Cosine Similarity
Pipeline:  Ingestion → Scoring → Sorting → Filtering (Top-N)
"""

import pandas as pd
import numpy as np
import math
from collections import defaultdict


# ─────────────────────────────────────────────────────────────
# STEP 0: LOAD DATASET
# ─────────────────────────────────────────────────────────────

def load_dataset(filepath: str) -> pd.DataFrame:
    """Load job roles and their associated skills from CSV."""
    df = pd.read_csv(filepath)
    df['skills'] = df['skills'].str.lower().str.strip()
    df['skill_list'] = df['skills'].apply(lambda x: x.split())
    return df


# ─────────────────────────────────────────────────────────────
# TF-IDF VECTORIZATION
# ─────────────────────────────────────────────────────────────

def compute_tf(skill_list: list) -> dict:
    """
    Term Frequency = count of term t in document / total terms in document.
    Each job role is treated as one 'document'.
    """
    tf = {}
    total = len(skill_list)
    for skill in skill_list:
        tf[skill] = tf.get(skill, 0) + 1
    for skill in tf:
        tf[skill] = tf[skill] / total
    return tf


def compute_idf(all_skill_lists: list) -> dict:
    """
    Inverse Document Frequency = log(Total Documents / Documents with term t)
    Penalizes generic skills that appear across many job roles.
    """
    total_docs = len(all_skill_lists)
    doc_freq = defaultdict(int)
    for skill_list in all_skill_lists:
        for skill in set(skill_list):
            doc_freq[skill] += 1
    idf = {}
    for skill, freq in doc_freq.items():
        idf[skill] = math.log(total_docs / freq)
    return idf


def compute_tfidf_matrix(df: pd.DataFrame):
    """
    Build TF-IDF vectors for all job roles.
    Returns: tfidf_matrix (dict), idf (dict), vocabulary (set)
    """
    all_skill_lists = df['skill_list'].tolist()
    idf = compute_idf(all_skill_lists)

    vocabulary = sorted(set(skill for lst in all_skill_lists for skill in lst))

    tfidf_matrix = {}
    for _, row in df.iterrows():
        tf = compute_tf(row['skill_list'])
        vector = {term: tf.get(term, 0) * idf.get(term, 0) for term in vocabulary}
        tfidf_matrix[row['job_role']] = vector

    return tfidf_matrix, idf, vocabulary


# ─────────────────────────────────────────────────────────────
# PIPELINE STEP 1 — INGESTION: Build User Profile Vector
# ─────────────────────────────────────────────────────────────

def build_user_vector(user_skills: list, idf: dict, vocabulary: list) -> dict:
    """
    Convert user-provided skills into a TF-IDF weighted vector
    mapped to the exact same vocabulary space as job role vectors.
    """
    user_skills = [s.lower().strip().replace(" ", "_") for s in user_skills]
    tf = compute_tf(user_skills)
    user_vector = {term: tf.get(term, 0) * idf.get(term, 0) for term in vocabulary}
    return user_vector


# ─────────────────────────────────────────────────────────────
# PIPELINE STEP 2 — SCORING: Cosine Similarity
# ─────────────────────────────────────────────────────────────

def cosine_similarity(vec_a: dict, vec_b: dict) -> float:
    """
    cos(θ) = (A · B) / (||A|| × ||B||)
    Measures angular alignment — invariant to vector magnitude.
    Score: 0 (no match) → 1 (perfect match)
    """
    dot_product = sum(vec_a.get(k, 0) * vec_b.get(k, 0) for k in vec_a)
    mag_a = math.sqrt(sum(v ** 2 for v in vec_a.values()))
    mag_b = math.sqrt(sum(v ** 2 for v in vec_b.values()))
    if mag_a == 0 or mag_b == 0:
        return 0.0  # Cold Start protection
    return dot_product / (mag_a * mag_b)


# ─────────────────────────────────────────────────────────────
# FULL 4-STEP RECOMMENDATION PIPELINE
# ─────────────────────────────────────────────────────────────

def get_recommendations(user_skills: list, df: pd.DataFrame, top_n: int = 3):
    """
    4-Step Pipeline:
      1. Ingestion  → capture user skills as TF-IDF vector
      2. Scoring    → cosine similarity against every job role
      3. Sorting    → descending by similarity score
      4. Filtering  → return Top-N results only

    Returns: (results list, cold_start bool)
    """
    tfidf_matrix, idf, vocabulary = compute_tfidf_matrix(df)
    user_vector = build_user_vector(user_skills, idf, vocabulary)

    # Cold Start check
    if all(v == 0 for v in user_vector.values()):
        return [], True

    # Step 2: Score every job role
    scores = [
        (job_role, cosine_similarity(user_vector, role_vector))
        for job_role, role_vector in tfidf_matrix.items()
    ]

    # Step 3: Sort descending
    scores.sort(key=lambda x: x[1], reverse=True)

    # Step 4: Filter Top-N
    results = []
    for job_role, score in scores[:top_n]:
        role_row = df[df['job_role'] == job_role].iloc[0]
        role_skills = role_row['skill_list']
        user_normalized = [s.lower().strip().replace(" ", "_") for s in user_skills]
        matched = [s for s in user_normalized if s in role_skills]
        results.append({
            "job_role": job_role,
            "score": round(score, 4),
            "percentage": round(score * 100, 1),
            "skills": role_skills,
            "matched_skills": matched,
        })

    return results, False


# ─────────────────────────────────────────────────────────────
# UTILITY
# ─────────────────────────────────────────────────────────────

def get_all_skills(df: pd.DataFrame) -> list:
    """Return sorted list of all unique skills in dataset."""
    return sorted({skill for lst in df['skill_list'] for skill in lst})