"""K-Means step of Project 3 (customer segmentation). Day 85 builds it, Day 86 reuses it.

Cluster numbers from K-Means are arbitrary, and they only repeat with the same data,
the same `random_state=42` and the same library versions (scikit-learn 1.9). The names in
SEGMENT_NAMES were written on Day 85 AFTER looking at the cluster profiles, so they belong
to those exact numbers. If you change anything above, check the profiles and rename.
"""
from sklearn.cluster import KMeans

K = 5   # chosen on Day 84 from the elbow. A judgment call, with K = 4 and K = 6 as side checks

SEGMENT_NAMES = {
    0: "Older, low income, low spending",
    1: "Young trend spenders",
    2: "Affluent big spenders",
    3: "Affluent low spenders",
    4: "Mature middle",
}


def fit_segments(X_scaled, k=K, random_state=42):
    """Fit K-Means with 10 random starts. Returns the fitted model and the cluster label of each customer."""
    model = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=random_state)
    return model, model.fit_predict(X_scaled)
