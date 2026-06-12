# Mini Recommendation Engine

## Overview

This project implements the core building blocks of a recommendation engine. It demonstrates how recommendations can be generated, scored, ranked, and evaluated using common techniques employed in modern recommendation systems.

The implementation is modular, making it easy to understand, test, and extend for larger applications.

---

## Features

### Similarity Calculation

Measures similarity between users, items, or skill sets using:

* Cosine Similarity
* Jaccard Similarity
* Pearson Correlation

### Candidate Generation

Generates recommendation candidates through:

* Collaborative Filtering
* Content-Based Filtering
* Popularity-Based Recommendations
* Hybrid Recommendation Strategy

### Scoring and Ranking

Ranks recommendation candidates using:

* Weighted scoring functions
* Multiple recommendation factors
* Top-N recommendation generation
* Recommendation explanations

### Evaluation Metrics

Evaluates recommendation quality using:

* Precision@K
* Recall@K
* NDCG@K (Normalized Discounted Cumulative Gain)

---

## Project Structure

```text
recommendation-engine-components/
├── similarity.py
├── candidate_gen.py
├── scorer.py
├── evaluator.py
├── test.py
└── README.md
```

---

## Component Details

### similarity.py

Provides similarity measurement functions for comparing users, items, or preferences.

#### Methods

```python
cosine_similarity(vec1, vec2)
jaccard_similarity(set1, set2)
pearson_correlation(ratings1, ratings2)
```

#### Handles

* Empty inputs
* Zero vectors
* Invalid rating lists

---

### candidate_gen.py

Generates potential recommendation candidates using different recommendation strategies.

#### Methods

```python
collaborative_candidates(user_id)
content_based_candidates(user_id)
popularity_candidates()
hybrid_candidates(user_id)
```

#### Features

* Supports cold-start users
* Combines multiple recommendation approaches
* Returns a limited set of candidates

---

### scorer.py

Calculates recommendation scores and ranks candidates.

#### Methods

```python
add_scorer(name, function, weight)
calculate_score(user_id, item_id, context)
rank_candidates(user_id, candidates, limit)
```

#### Features

* Custom scoring functions
* Weighted score aggregation
* Recommendation explanations
* Top-N ranking

---

### evaluator.py

Measures recommendation performance using common ranking metrics.

#### Methods

```python
precision_at_k(recommendations, relevant_items, k)
recall_at_k(recommendations, relevant_items, k)
ndcg_at_k(recommendations, relevant_items, k)
evaluate_all(recommendations_dict, ground_truth_dict, k)
```

#### Features

* Supports missing ground truth data
* Returns aggregated evaluation metrics
* Evaluates recommendation quality

---

## Recommendation Pipeline

```text
User Data
    ↓
Similarity Calculator
    ↓
Candidate Generator
    ↓
Scorer & Ranker
    ↓
Recommended Items
    ↓
Evaluator
```

---

## Getting Started

### Clone the Repository

```bash
git clone <repository-url>
cd recommendation-engine-components
```

### Run the Test Suite

```bash
python test.py
```

---

## Sample Output

```text
Cosine: 1.0
Jaccard: 0.3333333333333333
Pearson: 0.9999999999999998

Candidates:
['D', 'E', 'F']

Top Recommendations:
D 0.78
E 0.74
F 0.46

Evaluation Metrics:
{
  'precision': 0.6667,
  'recall': 1.0,
  'ndcg': 1.0
}

All tests completed successfully!
```

---

## Technologies Used

* Python 3
* math module
* collections module

---

## Applications

This project can serve as a foundation for:

* Movie Recommendation Systems
* E-Commerce Product Recommendations
* Course Recommendation Platforms
* Skill Recommendation Systems
* Content Personalization Engines

---

## Demo Video

YouTube Demonstration:

**Video Link:**
https://youtu.be/hMleL4Z-jq8

---

## Future Improvements

* Matrix Factorization
* User-Based Collaborative Filtering
* Item-Based Collaborative Filtering
* Real Dataset Integration
* Database Support
* API Integration
* Machine Learning-Based Ranking

---

## Author

Deepthi Pachigulla
