from pathlib import Path
import pickle

import faiss
import numpy as np


VECTOR_STORE_DIR = Path("/data/vector_store")
INDEX_PATH = VECTOR_STORE_DIR / "index.faiss"
METADATA_PATH = VECTOR_STORE_DIR / "metadata.pkl"


class VectorStore:
    def __init__(self):
        self.index = None
        self.metadata = []

    def build(self, embeddings, chunks):
        """
        Build a FAISS index from document embeddings.
        """

        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )

        dimension = embeddings.shape[1]

        # Inner product + normalized embeddings = cosine similarity
        self.index = faiss.IndexFlatIP(dimension)

        self.index.add(embeddings)

        self.metadata = chunks

    def save(self):
        """
        Save FAISS index and chunk metadata locally.
        """

        VECTOR_STORE_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            str(INDEX_PATH)
        )

        with open(METADATA_PATH, "wb") as file:
            pickle.dump(
                self.metadata,
                file
            )

    def load(self):
        """
        Load an existing FAISS index and metadata.
        """

        if not INDEX_PATH.exists():
            raise FileNotFoundError(
                f"FAISS index not found: {INDEX_PATH}"
            )

        if not METADATA_PATH.exists():
            raise FileNotFoundError(
                f"Metadata file not found: {METADATA_PATH}"
            )

        self.index = faiss.read_index(
            str(INDEX_PATH)
        )

        with open(METADATA_PATH, "rb") as file:
            self.metadata = pickle.load(file)

    def search(self, query_embedding, top_k=5):
        """
        Search the vector store and return
        relevant chunks with similarity scores.
        """

        if self.index is None:
            raise RuntimeError(
                "Vector store is not loaded."
            )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0]
        ):
            if index == -1:
                continue

            result = self.metadata[index].copy()

            result["score"] = float(score)

            results.append(result)

        return results