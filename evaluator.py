import math


class RecommendationEvaluator:

    @staticmethod
    def precision_at_k(
        recommendations,
        relevant_items,
        k
    ):
        if not recommendations:
            return 0

        recs = recommendations[:k]

        hits = len(
            set(recs).intersection(relevant_items)
        )

        return hits / k

    @staticmethod
    def recall_at_k(
        recommendations,
        relevant_items,
        k
    ):
        if not relevant_items:
            return 0

        recs = recommendations[:k]

        hits = len(
            set(recs).intersection(relevant_items)
        )

        return hits / len(relevant_items)

    @staticmethod
    def ndcg_at_k(
        recommendations,
        relevant_items,
        k
    ):
        dcg = 0

        for i, item in enumerate(
                recommendations[:k]):
            if item in relevant_items:
                dcg += 1 / math.log2(i + 2)

        ideal = sum(
            1 / math.log2(i + 2)
            for i in range(
                min(len(relevant_items), k)
            )
        )

        return dcg / ideal if ideal else 0

    def evaluate_all(
        self,
        recommendations_dict,
        ground_truth_dict,
        k
    ):
        precisions = []
        recalls = []
        ndcgs = []

        for user_id, recs in recommendations_dict.items():

            truth = ground_truth_dict.get(
                user_id,
                set()
            )

            precisions.append(
                self.precision_at_k(
                    recs,
                    truth,
                    k
                )
            )

            recalls.append(
                self.recall_at_k(
                    recs,
                    truth,
                    k
                )
            )

            ndcgs.append(
                self.ndcg_at_k(
                    recs,
                    truth,
                    k
                )
            )

        return {
            "precision":
                round(sum(precisions) /
                      len(precisions), 4),

            "recall":
                round(sum(recalls) /
                      len(recalls), 4),

            "ndcg":
                round(sum(ndcgs) /
                      len(ndcgs), 4)
        }