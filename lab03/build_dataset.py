"""Build lab03/dataset.npz from folders of images (one folder per class).

Usage:
    python build_dataset.py class0_folder class1_folder [--size 64] [--out dataset.npz]

Each folder must hold the images of one class. The first folder gets label 0,
the second label 1. X has shape (n_images, size*size); y has shape (n_images,).
"""
import argparse
import os
import numpy as np
from image_utils import image_to_features

EXT = (".jpg", ".jpeg", ".png", ".bmp", ".webp")


def build(folders, size=64):
    X, y, names = [], [], []
    for label, folder in enumerate(folders):
        for f in sorted(os.listdir(folder)):
            if f.lower().endswith(EXT):
                X.append(image_to_features(os.path.join(folder, f), size))
                y.append(label)
                names.append(f"{os.path.basename(folder)}/{f}")
    return np.stack(X), np.array(y), np.array(names)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folders", nargs=2)
    ap.add_argument("--size", type=int, default=64)
    ap.add_argument("--out", default="dataset.npz")
    a = ap.parse_args()
    X, y, names = build(a.folders, a.size)
    np.savez(a.out, X=X, y=y, names=names)
    print("X", X.shape, "y", y.shape, "class counts", np.bincount(y))
