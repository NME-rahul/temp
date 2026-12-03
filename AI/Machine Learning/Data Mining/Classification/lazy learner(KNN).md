# Lazy learners

These type of algorithm do not explictly learns on the dataset they just learns the data. when a new data point occurs they make prediction based on data distribution.

## K-nearest neighbour(KNN):-

KNN is a part of supervised learning. KNN Algorithm finds the K nearest data point in the training data set to the given point(unseen data point), based on similiarity such as Euclidean distance, the class with highest occurence in K neighbours will be considered as class of unseen data point


Given a dataset with input features X and corresponding labels Y, and a unseen data x_new.

1. Select the value of K.
2. Calculate the euclidean distance between x_new and each data point in X.
3. Arrange them distance in asscending order, Select first K number of distances and Count the class of k neighbours.
4. Class having highest count will be consider as class of new data x_new.


#### Applications

* Classification
* Recommendation system
* MEdical diagnosis: KNN can aid in disease identification based on the similarity of patient atrributs to those of known cases.
* Image Recognition
* Anamoly detection


#### Disadvantages

* Curse of dimensionality: The KNN doesn't perform well with High-dimensional data inputs.
* Prone to overfitting: Due to the curse of dimensionality KNN is also prone to overfitting.
* Does not scale well: It takes more memory and data storage compared to other classifier. this can be costly form both a time and money prespective.