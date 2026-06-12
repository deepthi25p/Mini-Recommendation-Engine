import math


class SimilarityCalculator:

    @staticmethod
    def cosine_similarity(vec1, vec2):
        if not vec1 or not vec2:
            return 0

        dot_product = sum(a * b for a, b in zip(vec1, vec2))

        norm1 = math.sqrt(sum(a * a for a in vec1))
        norm2 = math.sqrt(sum(b * b for b in vec2))

        if norm1 == 0 or norm2 == 0:
            return 0

        return dot_product / (norm1 * norm2)

    @staticmethod
    def jaccard_similarity(set1, set2):
        if not set1 and not set2:
            return 0

        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))

        return intersection / union if union else 0

    @staticmethod
    def pearson_correlation(ratings1, ratings2):
        n = len(ratings1)

        if n == 0 or n != len(ratings2):
            return 0

        mean1 = sum(ratings1) / n
        mean2 = sum(ratings2) / n

        numerator = sum(
            (a - mean1) * (b - mean2)
            for a, b in zip(ratings1, ratings2)
        )

        denominator1 = math.sqrt(
            sum((a - mean1) ** 2 for a in ratings1)
        )

        denominator2 = math.sqrt(
            sum((b - mean2) ** 2 for b in ratings2)
        )

        denominator = denominator1 * denominator2

        if denominator == 0:
            return 0

        return numerator / denominator