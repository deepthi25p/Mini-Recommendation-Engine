class RecommendationScorer:

    def __init__(self):
        self.scorers = []

    def add_scorer(self, name, function, weight):
        self.scorers.append({
            "name": name,
            "function": function,
            "weight": weight
        })

    def calculate_score(self, user_id, item_id, context):
        total_score = 0
        total_weight = 0

        explanation = []

        for scorer in self.scorers:
            score = scorer["function"](
                user_id,
                item_id,
                context
            )

            total_score += score * scorer["weight"]
            total_weight += scorer["weight"]

            explanation.append(
                f'{scorer["name"]}:{round(score,2)}'
            )

        final_score = (
            total_score / total_weight
            if total_weight > 0 else 0
        )

        return round(final_score, 4), explanation

    def rank_candidates(
        self,
        user_id,
        candidates,
        context,
        limit=10
    ):
        ranked = []

        for item in candidates:
            score, explanation = self.calculate_score(
                user_id,
                item,
                context
            )

            ranked.append(
                (item, score, explanation)
            )

        ranked.sort(
            key=lambda x: x[1],
            reverse=True
        )

        return ranked[:limit]