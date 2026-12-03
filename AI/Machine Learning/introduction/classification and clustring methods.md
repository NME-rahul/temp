# Methods of clustring and classification

## Density Based Clustring
1. DBSCAN
DBSCAN requires only two parameters
	* epsilon: it is the radius of the circle around the data points
	* minPoints: it is the min. number of data points requires in circle created above to classfiy as core point.

2. Optics
3. Denclue
4. HDBSCAN
5. Mean Shift Clustring

## Hierarchical Based Clustring
1. Agglomerative
agglomerative is a bottom-up approach, in which the algorithm starts taking all data points as single cluster and merging until one cluster is left.

2. Divisive
Divisive algorithm is the reverse of the agglomerative algorthm as it is a top-down approach.

## Partinoning Methods
1. K-mean clustering
it is a unsupervised learning, which groups the unlabeld dataset into different clusters. here K defines the number of predefined cluster. 

2. K-median clustering
K-median is same as K-mean but the only difference how centroids is updates, in K-mean centroids are updated by taking on mean isntead in K-median centroids are updated basd on median value.

3. Fuzzy c-means clustering

## Grid Based Methods
The grid based clustering methods use a multi resolution grid data structure. it quantize the object areas into a finite number of cells that form a grid structure on which all the operations for clustring are implementes.

1. STING(Statisitcal Information Grid)
2. CLIQUE(CLustering In QUEst)
3. WaveCluster
