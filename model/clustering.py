import pandas as pd
from sklearn.cluster import KMeans

def allocate_roommates(file, n_clusters=10):
    # Read CSV
    df = pd.read_csv(file)
    # Assuming numerical features for clustering
    features = df.select_dtypes(include=['int64', 'float64']).values

    # KMeans clustering
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(features)
    df['Roommate_Group'] = ['Group ' + str(i+1) for i in labels]
    return df
