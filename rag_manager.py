# import os
# import uuid
# import json
# from typing import List, Dict
# from dotenv import load_dotenv

# load_dotenv()

# from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain_community.vectorstores import FAISS

# # Free, offline, no-quota embedding model
# embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


# class RAGManager:
#     """Handles storing and retrieving corrective and validation data for the system."""

#     def __init__(self, persist_dir: str = "./rag_memory"):
#         self.persist_dir = persist_dir
#         self.embeddings = embedding_model

#         self.index_path = os.path.join(persist_dir, "faiss_index")

#         if os.path.exists(self.index_path):
#             self.db = FAISS.load_local(
#                 folder_path=self.index_path,
#                 embeddings=self.embeddings,
#                 allow_dangerous_deserialization=True
#             )
#         else:
#             self.db = FAISS.from_texts(
#                 ["Initializing empty FAISS index"],
#                 embedding_model,
#                 metadatas=[{"init": True}]
#             )
#             self._save()

#     def _save(self):
#         os.makedirs(self.persist_dir, exist_ok=True)
#         self.db.save_local(self.index_path)

#     def add_corrective_insight(self, insight_package: Dict):
#         try:
#             structured_data = {
#                 "session_id": insight_package.get("session_id"),
#                 "system_context": insight_package.get("system_context", {}),
#                 "behavioral_insights": insight_package.get("behavioral_insights", {}),
#                 "corrective_knowledge": insight_package.get("corrective_knowledge", {}),
#                 "validation_summary": insight_package.get("validation_summary", {})
#             }

#             paragraph = json.dumps(structured_data, indent=2)

#             self.db.add_texts(
#                 texts=[paragraph],
#                 metadatas=[{"session_id": structured_data["session_id"]}],
#                 ids=[str(uuid.uuid4())]
#             )

#             self._save()

#             print(f"Insight stored for session: {structured_data['session_id']}")
#             return {"status": "stored", "session_id": structured_data["session_id"]}

#         except Exception as e:
#             print(f"Error storing insight: {e}")
#             return {"status": "failed", "error": str(e)}

#     def fetch_context(self, query: str, k: int = 5) -> List[Dict]:
#         try:
#             results = self.db.similarity_search_with_score(query, k=k)
#             return [
#                 {"text": doc.page_content, "similarity": score}
#                 for doc, score in results
#             ]
#         except Exception as e:
#             print(f"Error fetching context: {e}")
#             return []

#     def clear_memory(self, confirm=False):
#         if confirm:
#             import shutil
#             if os.path.exists(self.index_path):
#                 shutil.rmtree(self.index_path)
#             self.__init__(self.persist_dir)
#             print("Memory cleared.")
#         else:
#             print("Pass confirm=True to clear memory.")

    




import os
import uuid
import json
from typing import List, Dict
from dotenv import load_dotenv

load_dotenv()

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Offline, free embedding model
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


class RAGManager:
    """Handles storing and retrieving corrective + feedback data for the system."""

    def __init__(self, persist_dir: str = "./rag_memory"):
        self.persist_dir = persist_dir
        self.embeddings = embedding_model

        self.index_path = os.path.join(persist_dir, "faiss_index")

        if os.path.exists(self.index_path):
            self.db = FAISS.load_local(
                folder_path=self.index_path,
                embeddings=self.embeddings,
                allow_dangerous_deserialization=True
            )
        else:
            self.db = FAISS.from_texts(
                ["Initializing empty FAISS index"],
                embedding_model,
                metadatas=[{"init": True}]
            )
            self._save()

    def _save(self):
        os.makedirs(self.persist_dir, exist_ok=True)
        self.db.save_local(self.index_path)

    def add_corrective_insight(self, insight_package: Dict):
        """Store insight + user feedback into FAISS."""
        try:
            structured_data = {
                "session_id": insight_package.get("session_id"),
                "system_context": insight_package.get("system_context", {}),
                "behavioral_insights": insight_package.get("behavioral_insights", {}),
                "corrective_knowledge": insight_package.get("corrective_knowledge", {}),
                "validation_summary": insight_package.get("validation_summary", {})
            }

            paragraph = json.dumps(structured_data, indent=2)

            self.db.add_texts(
                texts=[paragraph],
                metadatas=[{"session_id": structured_data["session_id"]}],
                ids=[str(uuid.uuid4())]
            )
            self._save()

            print(f"Insight stored for session: {structured_data['session_id']}")
            return {"status": "stored", "session_id": structured_data["session_id"]}
        except Exception as e:
            print(f"Error storing insight: {e}")
            return {"status": "failed", "error": str(e)}

    def fetch_context(self, query: str, k: int = 5) -> List[Dict]:
        """Search FAISS for similar insight blocks."""
        try:
            results = self.db.similarity_search_with_score(query, k=k)
            return [
                {"text": doc.page_content, "similarity": score}
                for doc, score in results
            ]
        except Exception as e:
            print(f"Error fetching context: {e}")
            return []

    def get_all_feedback(self) -> List[str]:
        """Retrieve all user_feedback fields across FAISS memory."""
        all_feedback = []

        try:
            for _id, doc in self.db.docstore._dict.items():
                try:
                    data = json.loads(doc.page_content)
                    fb = data.get("behavioral_insights", {}).get("user_feedback")
                    if fb:
                        all_feedback.append(fb)
                except:
                    continue
        except:
            pass

        return all_feedback

    def clear_memory(self, confirm=False):
        if confirm:
            import shutil
            if os.path.exists(self.index_path):
                shutil.rmtree(self.index_path)
            self.__init__(self.persist_dir)
            print("Memory cleared.")
        else:
            print("Pass confirm=True to clear memory.")
