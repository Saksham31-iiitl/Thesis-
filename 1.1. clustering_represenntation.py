import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Load mote locations
mote_locs = pd.read_csv('mote_locs.txt', sep='\s+', header=None, names=['mote_id', 'x', 'y'])

# K-Means clustering
kmeans = KMeans(n_clusters=4, random_state=42)
mote_locs['cluster'] = kmeans.fit_predict(mote_locs[['x', 'y']])

# Plot clusters
plt.figure(figsize=(8, 6))
for i in range(4):
    cluster = mote_locs[mote_locs['cluster'] == i]
    plt.scatter(cluster['x'], cluster['y'], label=f'Cluster {i}')
plt.xlabel('X Coordinate')
plt.ylabel('Y Coordinate')
plt.title('Sensor Node Clustering (K=4)')
plt.legend()
plt.grid(True)
plt.show()
