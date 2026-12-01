[notes.md](https://github.com/user-attachments/files/35693108/notes.md)
# Day 85: Project 3 — K-Means, PCA Picture and Cluster Profiles

## Quick Overview
- **Topic:** Fitting K-Means with K = 5, checking how much to trust the clusters, drawing them with PCA, and profiling each one
- **What I learned:** A cluster is only worth naming if it is stable and suggests a different action. K-Means always returns K groups, so the checks matter as much as the picture
- **Tools:** Python, pandas, scikit-learn (`KMeans`, `PCA`, `silhouette_samples`, `adjusted_rand_score`), matplotlib, Jupyter Notebook
- **Data note:** the Mall Customers sample dataset (200 customers). The raw file is not in this folder, see `data/README.md`
- **Code:** `segmentation_data.py` (loading and scaling, from Day 84) and `segmentation_model.py` (the K-Means step and the segment names)
- **Run with:** scikit-learn 1.9, pandas 3.0

## Introduction
- Day 84 prepared the data and chose K = 5. That choice was a judgment call: the elbow was clear on Income + Spending and gentle on all three columns
- Day 85 fits the model, then tests it before anyone builds a story on it
- Three rules for the day: check the clusters instead of assuming they are right, name the clusters only after reading the profiles, and remember the Spending Score is a mall-assigned number, not money

## Definitions
- **K-Means:** assign each customer to the nearest of K centers, move each center to the middle of its group, repeat
- **Cluster label:** the group number K-Means gives each customer. The numbers are arbitrary
- **PCA:** squeezes the scaled columns into fewer axes that keep as much of the spread as possible. Here, 3 columns become 2 axes, for a picture
- **Loadings:** how much each original column contributes to a PCA axis
- **Cluster profile:** the average of each original column inside a cluster (a groupby)
- **Silhouette:** how well a customer fits its own cluster compared with the next closest one (-1 to 1)
- **Adjusted Rand index (ARI):** how similar two groupings of the same customers are. 1.0 = identical, 0 = no more alike than random
- **Hypothesis:** a business idea that has not been tested

## Important Concepts
- **K = 5 result**
  - Cluster sizes: 20, 54, 40, 39 and 47 customers. Inertia 168.2, the same as Day 84
  - The label is now a column in the data (`df["cluster"]`)
- **How good are the clusters? (silhouette)**
  - Overall 0.417: fair structure, not sharp separation
  - By cluster: 0 = 0.332, 1 = 0.382, 2 = 0.536, 3 = 0.305, 4 = 0.484. Cluster 2 is the cleanest, cluster 3 the weakest
  - 2.5% of customers fit another cluster better than their own
- **The PCA picture**
  - Two axes keep 77.6% of the spread (PC1 44.3%, PC2 33.3%). About a fifth is hidden
  - PC1 is Age against Spending (loadings 0.71 and -0.71): further right means older with a lower spending score
  - PC2 is almost only Income (loading 1.00): higher up means higher income
  - Because PCA hides some information, I also plotted the clusters in the original columns (Income vs Spending, Age vs Spending)
- **Cluster profiles (averages in the original units)**

  | Cluster | Customers | Age | Income (k$) | Spending score |
  |---|---|---|---|---|
  | 0 | 20 (10%) | 46.2 | 26.8 | 18.4 |
  | 1 | 54 (27%) | 25.2 | 41.1 | 62.2 |
  | 2 | 40 (20%) | 32.9 | 86.1 | 81.5 |
  | 3 | 39 (20%) | 39.9 | 86.1 | 19.4 |
  | 4 | 47 (24%) | 55.6 | 54.4 | 48.9 |

  - The groups overlap inside, so the averages hide a lot. For example, cluster 1 spans incomes of 15 to 67 and cluster 3 spans ages of 19 to 59
- **Gender was not used, as an outside check**
  - Share of women per cluster: 60%, 59%, 55%, 49% and 57%, against 56% overall
  - With 20 to 54 customers per cluster, differences of a few points are noise. The clusters do not split by gender
- **Stability checks**
  - **Random starts:** with `n_init=1`, only 11 of 20 seeds gave the same groups (lowest ARI 0.63). With `n_init=10`, all 20 did
  - **Different customers:** refit on 50 resamples and label all 200 customers with each refit. ARI against the main groups: mean 0.82, lowest 0.62, highest 1.00. 28 of 50 had an ARI of at least 0.8
  - So the groups are similar after resampling, but not identical: the boundaries between neighbors move
  - **K = 4 and K = 6:** ARI against K = 5 is 0.85 and 0.78. Silhouette 0.404 (K = 4), 0.417 (K = 5), 0.428 (K = 6)
- **What K = 6 would change (Mini Challenge)**
  - It splits only the young trend spenders in two: 30 customers with a higher income and lower spending (about 54k, score 51) and 23 customers with a low income and high spending (about 25k, score 78)
  - The other four K = 5 clusters stay mostly together (98%, 96%, 85% and 100% of each land in one K = 6 cluster)
  - So K = 5 is a reasonable choice, and K = 6 would only add detail inside one segment
- **Named segments (named after reading the profiles) and ideas to test**

  | Cluster | Name | Customers | Idea to test |
  |---|---|---|---|
  | 0 | Older, low income, low spending | 20 | Low priority for costly campaigns. Value deals, cheap channels |
  | 1 | Young trend spenders | 54 | Social media and app promotions, trend items |
  | 2 | Affluent big spenders | 40 | Loyalty rewards, early access, premium ranges |
  | 3 | Affluent low spenders | 39 | Ask why they spend little. Premium or experience offers |
  | 4 | Mature middle | 47 | In-store and email, loyalty reminders, convenience |

  - The affluent low spenders may be the biggest untapped group, but that is a hypothesis: high income and a low spending score does not tell us why
- **Practice:** share of customers under 30 per cluster: 5%, 72%, 20%, 18% and 0%. The highest is the young trend spenders (cluster 1)

## Step-by-Step Explanation
- **Step 1:** Load and scale the data with the Day 84 code
- **Step 2:** Fit `KMeans(n_clusters=5, init="k-means++", n_init=10, random_state=42)` and add the label to the data
- **Step 3:** Check silhouette overall and by cluster
- **Step 4:** Run PCA with 2 components, read the loadings, and plot the clusters. Also plot them in the original columns
- **Step 5:** Profile each cluster with a groupby in the original units, and check the ranges inside each cluster
- **Step 6:** Run an outside check with a column that was not used (Gender)
- **Step 7:** Test stability with random seeds, resampled customers, and K = 4 and K = 6
- **Step 8:** Only now give the clusters names, and write the business ideas as hypotheses

## Examples
- **Reading the PCA chart:** cluster 2 (affluent big spenders) sits top-left: high income and young, with high spending. Cluster 0 sits bottom-right: low income, older, with low spending
- **Reading the profile table:** clusters 2 and 3 have the same average income (86k) but very different spending (82 and 19). Income alone cannot tell them apart. Spending does
- **Reading stability:** "mean ARI 0.82" means that after refitting on resampled customers, the groups are mostly the same but a few customers move to a neighbor

## Common Mistakes
- Treating the cluster number as a ranking (0 is not better than 4)
- Naming clusters before profiling them, then finding data that fits the names
- Reading the PCA picture as the full truth. It keeps 78% of the spread
- Trusting averages when the clusters overlap
- Skipping stability checks because K-Means always returns an answer
- Using one random start (`n_init=1`)
- Putting a business story on a cluster with no test behind it
- Forgetting that cluster numbers can change if the data, `random_state` or library version changes

## Interview Questions
- How does K-Means work, and what does `n_init` do?
- What does PCA do? What do the loadings tell you?
- How do you decide whether clusters are good? What are silhouette and ARI?
- How would you test whether a clustering is stable?
- How do you profile and name clusters without fooling yourself?
- Why are cluster labels arbitrary, and what problem does that cause?
- Why can K-Means return clusters even when the data has no real groups?
- How would you turn a segment into a business action, and how would you test it?

## Key Takeaways
- Fit, then check: silhouette, stability, and an outside column
- Profile in the original units and look at the ranges, not only the averages
- Names come after the profile, and business ideas are hypotheses until tested
- Clusters of this data are fair and fairly stable, not sharp and not identical every time
- Use PCA as a picture, and also look at the original columns
- Keep `n_init=10` and a fixed `random_state`

## Limits (honest notes)
- This is a small teaching dataset (200 customers), and the smallest cluster has only 20
- The Spending Score is assigned by the mall. There is no revenue, no purchases and no campaign data
- Silhouette 0.42 means fair structure. Some customers sit near the border between two clusters
- Cluster numbers and names only hold for this data, `random_state=42` and scikit-learn 1.9
- The business ideas have not been tested, and association is not cause
- Resampling is a rough check (50 resamples, and each leaves out about 37% of customers)
- Age, Income and Spending are the only columns, so a segment can only be described by them

## Summary
- K-Means with K = 5 gave clusters of 20, 54, 40, 39 and 47 customers
- The clusters are fair (silhouette 0.42) and fairly stable (mean ARI 0.82 on resampled customers)
- PCA keeps 78% of the spread: PC1 is Age against Spending, PC2 is Income
- Profiles: young trend spenders, affluent big spenders, affluent low spenders, a mature middle, and a small older, low income, low spending group
- Gender was not used and does not split the clusters
- K = 6 would only split one segment (the young trend spenders) in two
- The business ideas are hypotheses. Next: Day 86, the Project 3 README and portfolio polish
