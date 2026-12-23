from typing import List, Dict
import re


class WorkforceKnowledgeBase:
    """
    Local workforce knowledge base.
    Stores and retrieves relevant information
    for Retrieval-Augmented Generation (RAG).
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

    @staticmethod
    def tokenize(text: str) -> set:
        """Convert text into normalized keywords."""
        return set(re.findall(r"[a-z0-9]+", text.lower()))

    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Retrieve the most relevant documents using
        keyword-based similarity scoring.
        """

        if not query or not query.strip():
            return []

        query_words = self.tokenize(query)

        if not query_words:
            return []

        scored_documents = []

        for document in self.documents:
            document_words = self.tokenize(
                document["topic"] + " " + document["content"]
            )

            matched_words = query_words.intersection(document_words)
            score = len(matched_words)

            if score > 0:
                scored_documents.append({
                    "id": document["id"],
                    "topic": document["topic"],
                    "content": document["content"],
                    "relevance_score": score
                })

        scored_documents.sort(
            key=lambda item: item["relevance_score"],
            reverse=True
        )

        return scored_documents[:max(1, top_k)]


knowledge_base = WorkforceKnowledgeBase()


def retrieve_knowledge(query: str, top_k: int = 3) -> List[Dict]:
    """Public function for retrieving workforce knowledge."""
    return knowledge_base.retrieve(query, top_k)
  
