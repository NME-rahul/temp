# Cross -Validation
* Cross Validation is a technique used in machine learning to evaluate the performance of a model on unseen data. It involves dividing the available data into mulitiple subset, using one of them as a validation set and rest for training set.
* finally results from each steps are averaged to produce a more robust estimate of the model's performance.
* The urpose of cross-validation is prevent overfittin, which occurs when a model id trained too well on the training data and perform poorly on new data.

## Leave-One-Out Cross-Validation(LOOCV)
* It is a special case of cross validation.
* In this technique, every data point of dataset is used for training except 1 that is used for the validation. for example if dataset have n samples then n-1 will be used for training and 1 for validation.

1. advantages
2. Disadvantages


## K-Fold
* The procedure has a single parameter called K that refers to the number of split of data.
1. shuffle the dataset randomly.
2. split the dataset into k parts
3. for k times
	a. select a group as a training set and a validation set and for every iteration select a different group
4. evaulaute the model.


k=10 is best value for every type of variance, the appropriate k value is choosed the bases of variance of data.


# Nested Cross-Validation
* in nested cross-validation we have double loop, an outer loop serving for the quality of loop and inner loop serving for selection of parameter.

* The outer loop split the data into test and training data then again each training data split according to K-fold or LOOCV method.

* The outer layer will be used for estimating the quality of models trained on the inner layer
* The inner layer will be used for slecting the best model.

* You not just the improve the quality of the model but the quality of procedure for model selection.