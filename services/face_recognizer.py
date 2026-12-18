import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from config.config import SIMILARITY_THRESHOLD


def recognize_face(face_embedding, employee_data, embeddings_matrix):
    if embeddings_matrix.size == 0:
        return None, -1

    similarities = np.dot(embeddings_matrix, face_embedding)

    best_index = np.argmax(similarities)
    highest_similarity = similarities[best_index]

    if highest_similarity > SIMILARITY_THRESHOLD:
        return employee_data[best_index], highest_similarity

    return None, highest_similarity