from typing import Dict, List

from app.knowledge_base import retrieve_knowledge


class WorkforceRAGPipeline:
    """
    Retrieval-Augmented Generation pipeline.

    Retrieves relevant workforce knowledge and creates
    a context-based response using retrieved documents.
    """

    def __init__(self, top_k: int = 3):
        self.top_k = top_k

    def retrieve_context(self, query: str) -> List[Dict]:
        """Retrieve relevant documents from the knowledge base."""
        return retrieve_knowledge(query, self.top_k)

    def generate_response(
        self,
        query: str,
        documents: List[Dict]
    ) -> str:
        """
        Generate a grounded response using retrieved context.
        This version uses extractive synthesis, not an LLM.
        """

        if not documents:
            return (
                "I could not find relevant information in the "
                "workforce knowledge base. Please try asking about "
                "recruitment, employee retention, workforce planning, "
                "training, performance, employee engagement, or skill gaps."
            )

        context = " ".join(
            document["content"] for document in documents
        )

        topics = ", ".join(
            document["topic"] for document in documents
        )

        return (
            f"Based on the workforce knowledge base, here is the "
            f"information related to your question: {context} "
            f"Retrieved topics: {topics}."
        )

    def ask(self, query: str) -> Dict:
        """Run the complete retrieval-augmented answering pipeline."""

        if not query or not query.strip():
            return {
                "status": "error",
                "query": query,
                "retrieved_documents": [],
                "response": "Please enter a workforce-related question."
            }

        documents = self.retrieve_context(query)
        response = self.generate_response(query, documents)

        return {
            "status": "success",
            "query": query,
            "retrieved_documents": [
                {
                    "id": document["id"],
                    "topic": document["topic"],
                    "relevance_score": document["relevance_score"]
                }
                for document in documents
            ],
            "response": response
        }


workforce_rag = WorkforceRAGPipeline()


def answer_with_rag(query: str) -> Dict:
    """Public function to ask questions using the RAG pipeline."""
    return workforce_rag.ask(query)
  
