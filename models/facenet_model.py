import cv2
import numpy as np
from keras_facenet import FaceNet

# Load FaceNet model once (singleton style)
embedder = FaceNet()


def preprocess_face(face: np.ndarray) -> np.ndarray:
    """
    Preprocess a cropped face image for FaceNet.

    Steps:
    1. Convert BGR (OpenCV) to RGB
    2. Resize to 160x160
    3. Convert to float32
    4. Normalize to [-1, 1]
    5. Add batch dimension
    """

    if face is None or face.size == 0:
        raise ValueError("Invalid face image provided.")

    # Convert BGR → RGB
    face = cv2.cvtColor(face, cv2.COLOR_BGR2RGB)

    # Resize with proper interpolation
    face = cv2.resize(face, (160, 160), interpolation=cv2.INTER_AREA)

    # Convert to float32
    face = face.astype(np.float32)

    # Normalize to [-1, 1]
    #face = (face - 127.5) / 128.0

    # Add batch dimension (1, 160, 160, 3)
    face = np.expand_dims(face, axis=0)

    return face


def get_embedding(face: np.ndarray) -> np.ndarray:
    """
    Generate L2-normalized embedding vector for a single face image.

    Args:
        face (np.ndarray): Cropped face image (BGR format).

    Returns:
        np.ndarray: L2-normalized embedding vector (1D).
    """

    if face is None or face.size == 0:
        raise ValueError("Invalid face input for embedding.")

    # Preprocess image (resize, normalize, batch dimension)
    processed_face = preprocess_face(face)

    # Generate embedding (output shape: (1, embedding_dim))
    embedding = embedder.embeddings(processed_face)

    if embedding is None or len(embedding) == 0:
        raise RuntimeError("Failed to generate embedding.")

    embedding = embedding[0].astype(np.float32)

    # L2 normalization with numerical stability
    norm = np.linalg.norm(embedding) + 1e-10
    embedding = embedding / norm

    return embedding