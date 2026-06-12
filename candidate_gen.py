from collections import Counter


class CandidateGenerator:

    def __init__(self, user_history, item_similarity):
        self.user_history = user_history
        self.item_similarity = item_similarity

    def collaborative_candidates(self, user_id, limit=20):
        if user_id not in self.user_history:
            return self.popularity_candidates(limit)

        user_items = set(self.user_history[user_id])

        candidates = []

        for other_user, items in self.user_history.items():
            if other_user == user_id:
                continue

            overlap = user_items.intersection(items)

            if overlap:
                candidates.extend(
                    item for item in items
                    if item not in user_items
                )

        return list(set(candidates))[:limit]

    def content_based_candidates(self, user_id, limit=20):
        if user_id not in self.user_history:
            return []

        candidates = set()

        for item in self.user_history[user_id]:
            candidates.update(
                self.item_similarity.get(item, [])
            )

        return list(candidates)[:limit]

    def popularity_candidates(self, limit=20):
        counter = Counter()

        for items in self.user_history.values():
            counter.update(items)

        return [item for item, _ in counter.most_common(limit)]

    def hybrid_candidates(self, user_id, limit=20):
        combined = (
            self.collaborative_candidates(user_id, limit)
            + self.content_based_candidates(user_id, limit)
            + self.popularity_candidates(limit)
        )

        seen = set()
        result = []

        for item in combined:
            if item not in seen:
                seen.add(item)
                result.append(item)

        return result[:limit]