from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class WorkforceKnowledgeBase:
    """
    Local workforce knowledge base.
    Retrieves relevant documents using TF-IDF
    vectorization and cosine similarity.
    """

    def __init__(self):
        self.documents = [
            {
                "id": "doc1",
                "topic": "recruitment",
                "content": (
                    "Recruitment is the process of identifying job "
                    "requirements, sourcing candidates, screening resumes, "
                    "conducting interviews, and selecting suitable applicants."
                )
            },
            {
                "id": "doc2",
                "topic": "employee retention",
                "content": (
                    "Employee retention focuses on keeping talented employees "
                    "through career development, recognition, competitive "
                    "benefits, employee engagement, and a positive workplace."
                )
            },
            {
                "id": "doc3",
                "topic": "workforce planning",
                "content": (
                    "Workforce planning helps organizations identify current "
                    "staffing needs, forecast future workforce requirements, "
                    "analyze skill gaps, and allocate human resources effectively."
                )
            },
            {
                "id": "doc4",
                "topic": "employee training",
                "content": (
                    "Employee training improves workforce capabilities through "
                    "technical learning, communication development, mentoring, "
                    "and continuous professional development."
                )
            },
            {
                "id": "doc5",
                "topic": "performance management",
                "content": (
                    "Performance management evaluates employee contributions "
                    "using measurable goals, regular feedback, performance "
                    "reviews, and improvement plans."
                )
            },
            {
                "id": "doc6",
                "topic": "employee engagement",
                "content": (
                    "Employee engagement improves when organizations encourage "
                    "communication, collaboration, recognition, feedback, "
                    "and employee participation."
                )
            },
            {
                "id": "doc7",
                "topic": "skill gap analysis",
                "content": (
                    "Skill gap analysis compares employees' existing skills "
                    "with the skills required for business goals. It helps "
                    "organizations identify learning and hiring needs."
                )
            }
        ]

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.document_texts = [
            document["topic"] + " " + document["content"]
            for document in self.documents
        ]

        self.document_vectors = self.vectorizer.fit_transform(
            self.document_texts
        )

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Retrieve relevant documents using TF-IDF
        and cosine similarity.
        """

        if not query or not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        similarity_scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = similarity_scores.argsort()[::-1]

        results = []

        for index in ranked_indices:
            score = float(similarity_scores[index])

            if score <= 0:
                continue

            document = self.documents[index]

            results.append({
                "id": document["id"],
                "topic": document["topic"],
                "content": document["content"],
                "relevance_score": round(score, 4)
            })

            if len(results) >= max(1, top_k):
                break

        return results


knowledge_base = WorkforceKnowledgeBase()


def retrieve_knowledge(query: str, top_k: int = 3) -> List[Dict]:
    """Public function for retrieving workforce knowledge."""
    return knowledge_base.retrieve(query, top_k)
    
