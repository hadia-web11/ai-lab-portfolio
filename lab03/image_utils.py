"""Lab 03 - image feature utilities.

image_to_features(path, size) performs: load -> resize -> grayscale -> flatten,
and always returns a 1-D vector of length size * size, whatever the input size.
"""
import os
import numpy as np
from PIL import Image


def image_to_features(path, size=64):
    """Load an image and return its grayscale pixels as a flat feature vector.

    Parameters
    ----------
    path : str or os.PathLike
        Path to an image file (any format Pillow can read).
    size : int or (int, int)
        Target (width, height). An int means a square size x size image.

    Returns
    -------
    numpy.ndarray, dtype uint8, shape (width * height,)
    """
    if isinstance(size, int):
        size = (size, size)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Image not found: {path}")
    with Image.open(path) as img:
        img = img.convert("RGB")                 # consistent 3 channels
        img = img.resize(size, Image.LANCZOS)    # fixed dimensions
        img = img.convert("L")                   # grayscale: 3 -> 1 channel
        return np.array(img).flatten()           # row-major 2-D -> 1-D
