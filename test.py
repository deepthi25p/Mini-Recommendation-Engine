from similarity import SimilarityCalculator
from candidate_gen import CandidateGenerator
from scorer import RecommendationScorer
from evaluator import RecommendationEvaluator

# --------------------------
# SAMPLE DATA
# --------------------------

user_history = {
    1: ["A", "B", "C"],
    2: ["B", "C", "D"],
    3: ["C", "D", "E"]
}

item_similarity = {
    "A": ["D", "E"],
    "B": ["E"],
    "C": ["F"]
}

# --------------------------
# SIMILARITY TESTS
# --------------------------

print("Cosine:",
      SimilarityCalculator.cosine_similarity(
          [1, 2, 3],
          [1, 2, 3]
      ))

print("Jaccard:",
      SimilarityCalculator.jaccard_similarity(
          {"Python", "SQL"},
          {"Python", "ML"}
      ))

print("Pearson:",
      SimilarityCalculator.pearson_correlation(
          [5, 4, 3],
          [5, 4, 3]
      ))

# --------------------------
# CANDIDATE GENERATOR
# --------------------------

generator = CandidateGenerator(
    user_history,
    item_similarity
)

candidates = generator.hybrid_candidates(1)

print("\nCandidates:")
print(candidates)

# --------------------------
# SCORER
# --------------------------

scorer = RecommendationScorer()


def popularity_score(user, item, context):
    return context["popularity"].get(item, 0)


def recency_score(user, item, context):
    return context["recency"].get(item, 0)


scorer.add_scorer(
    "popularity",
    popularity_score,
    0.6
)

scorer.add_scorer(
    "recency",
    recency_score,
    0.4
)

context = {
    "popularity": {
        "D": 0.9,
        "E": 0.7,
        "F": 0.5
    },
    "recency": {
        "D": 0.6,
        "E": 0.8,
        "F": 0.4
    }
}

ranked = scorer.rank_candidates(
    1,
    candidates,
    context,
    limit=5
)

print("\nTop Recommendations:")

for item, score, explanation in ranked:
    print(item, score, explanation)

# --------------------------
# EVALUATION
# --------------------------

recommendations = {
    1: [item for item, _, _ in ranked]
}

ground_truth = {
    1: {"D", "E"}
}

evaluator = RecommendationEvaluator()

metrics = evaluator.evaluate_all(
    recommendations,
    ground_truth,
    k=3
)

print("\nEvaluation Metrics:")
print(metrics)

print("\nAll tests completed successfully!")