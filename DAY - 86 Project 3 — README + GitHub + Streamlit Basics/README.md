# Customer Segmentation with K-Means (Mall Customers)

A learning project from my 90-day data science challenge (Project 3, Days 84 to 86). It groups 200 mall customers into segments a marketing team could treat differently, and it checks how much those segments can be trusted.

## Summary
- **Goal:** find groups of similar customers from three columns: age, annual income and spending score
- **Method:** data checks and EDA, `StandardScaler`, K-Means with K = 5 (chosen with the elbow method, silhouette score and resampling), a PCA picture, and cluster profiles
- **Result:** five segments, listed below. The clusters are **fair, not sharp** (silhouette 0.42) and **fairly stable** (mean agreement 0.82 when refitted on resampled customers)
- **Not done:** none of the business ideas has been tested. The data has no sales, no campaigns and no results

## The data
| | |
|---|---|
| Source | Mall Customers sample dataset (Kaggle, "Customer Segmentation Tutorial in Python") |
| Rows | 200 customers, no missing values, no duplicates |
| Columns used | Age (18 to 70), Annual Income (15 to 137 k$), Spending Score (1 to 99) |
| Not used | CustomerID, Gender (a label, and it did not separate the customers) |
| Caution | The Spending Score is a number the mall assigned. It is not money spent |

The raw file is not in this repository. See `data/README.md` in each day folder for where to get it. The notebooks download a public copy if the file is missing.

## What I did
1. **Checked and explored the data.** Clean data, two income outliers (both 137k, kept). Age and Spending are moderately linked (r = -0.33). Income is unrelated to both
![Distributions of Age, Income and Spending](images/distributions_hist_box.png)

2. **Scaled** the three columns with `StandardScaler`. Even though the raw spreads were similar, scaling changed the groups (agreement with the unscaled version: 0.60)
3. **Chose K.** With Income and Spending only, the elbow is clear at K = 5. With all three columns it is gentle (K = 4 to 6) and the silhouette score is flat. Resampling the customers 30 times, the elbow rule picked K = 5 in 29 of 30 runs with two columns and 16 of 30 with three. I chose K = 5 as a **judgment call**
4. **Fitted K-Means** with `n_init=10` and a fixed `random_state`
5. **Checked the clusters:** silhouette overall and by cluster, 50 refits on resampled customers, K = 4 and K = 6 side checks, and Gender as an outside column
6. **Drew and profiled** the clusters, and only then named them

![Elbow curves](images/elbow_curves.png)

## Results

### The five segments
I named the segments **after** reading the profiles. Averages are in years, k$ and score points.

| Cluster | Segment | Customers | Age | Income (k$) | Spending score | Idea to test |
|---|---|---|---|---|---|---|
| 0 | Older, low income, low spending | 20 (10%) | 46 | 27 | 18 | Low priority for costly campaigns. Value deals, cheap channels |
| 1 | Young trend spenders | 54 (27%) | 25 | 41 | 62 | Social media and app promotions, trend items |
| 2 | Affluent big spenders | 40 (20%) | 33 | 86 | 82 | Loyalty rewards, early access, premium ranges |
| 3 | Affluent low spenders | 39 (20%) | 40 | 86 | 19 | Ask why they spend little. Premium or experience offers |
| 4 | Mature middle | 47 (24%) | 56 | 54 | 49 | In-store and email, loyalty reminders, convenience |

### PCA picture
PCA squeezes the three scaled columns into two axes and keeps 78% of the spread. PC1 is Age against Spending (further right means older with a lower spending score). PC2 is almost only Income (higher up means higher income).

![The five clusters in 2D (PCA)](images/pca_clusters.png)

### Segment map
![Segment map](images/segment_map_bubbles.png)

### Cluster profiles
![Cluster profile heatmap](images/cluster_profile_heatmap.png)

### The same clusters in the original columns
PCA hides about a fifth of the spread, so this view shows the clusters without a projection.

![Clusters in Income vs Spending and Age vs Spending](images/raw_feature_view.png)

## How much to trust the segments
- **Silhouette 0.42:** fair structure. Cluster 2 (0.54) is the cleanest, cluster 3 (0.31) the weakest. 2.5% of customers fit another cluster better than their own
- **Stability:** refitting K-Means on 50 resampled sets of customers and labeling all 200 customers gave groups that agree with the main ones with a mean score of 0.82 (1.0 = identical). The boundaries between neighbors move, the overall picture does not
- **Random starts:** with one start only 11 of 20 seeds gave the same groups. With `n_init=10`, all 20 did
- **K = 4 and K = 6:** close to K = 5 (agreement 0.85 and 0.78). K = 6 only splits the young trend spenders in two, by income
- **Gender** was not used, and every cluster is 49% to 60% women (56% overall), so the segments do not split by gender

![Stability](images/stability_bootstrap_ari.png)

## Key insights (all are hypotheses)
1. **Income alone does not predict spending.** Two segments have the same average income (86k) and very different spending scores (82 and 19). The affluent low spenders are 20% of the customers, and they may be the biggest untapped group. Why they spend little is the first thing to find out
2. **The largest segment is young.** The young trend spenders are 27% of the customers, with an average age of 25 and an above-average spending score. 72% of them are under 30
3. **Older customers score lower on spending.** The two older segments (46 and 56 years) have scores of 18 and 49. This fits the moderate link between Age and Spending (r = -0.33)
4. **Gender does not separate the segments**

## Limits
- It is a small teaching dataset (200 customers). The smallest segment has only 20 customers
- The Spending Score is assigned by the mall. There is no revenue, no purchase history and no campaign data
- K = 5 was a judgment call. K = 4 and K = 6 are also defensible
- The clusters overlap at the edges. Averages hide the spread inside each segment
- Cluster numbers and names hold only for this data, `random_state=42` and scikit-learn 1.9
- The ideas to test are ideas. Association is not cause, and nothing here has been tried on real customers

## Repository layout
| Folder or file | What it holds |
|---|---|
| `Day_84_Customer_Segmentation_EDA_Clustering/` | data checks, EDA, scaling, the elbow and the choice of K |
| `Day_85_Customer_Segments_KMeans_PCA_Insights/` | K-Means, PCA, profiles, stability checks, segment names |
| `Day_86_Project3_README_Streamlit_Basics/` | this README and the Streamlit practice apps |
| `segmentation_data.py` | loading and scaling (reused across days) |
| `segmentation_model.py` | the K-Means step and the segment names |

## How to run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter
jupyter notebook          # open the notebooks in the Day 84 and Day 85 folders, in order
```
The notebooks use `data/Mall_Customers.csv` if it is there, otherwise they download a public copy.

## Bonus: a small CSV explorer (Streamlit)
While finishing this project I built a simple Streamlit app that opens any CSV, shows `df.describe()`, and draws a histogram of a chosen column. It is a separate practice tool.

```bash
pip install -r requirements.txt
streamlit run app_csv_explorer.py
```

![CSV explorer showing the Mall Customers file](images/streamlit_explorer_spending.png)

## What I learned
- Always check a clustering instead of trusting it: K-Means returns K groups even when the data has none
- A gentle elbow is a judgment call, so use more than one way to choose K
- Name segments after the profile, and label business ideas as hypotheses until they are tested
