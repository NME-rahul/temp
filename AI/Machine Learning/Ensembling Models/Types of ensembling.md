## Types of Ensembling

1. Bagging(Bootstrap Aggregating)
* Same model but different Subset of training data for each model.
* It Involves training multiple instances of the same model on different subset of the training data.
* Each model produces it's own prediction, and the final prediction is often obtaining by averaging(for regression) or majority voting(for classification).

2. Boosting
* multiple models sequentially, where each next model focuses on the mistake made by the previous model.
* Prediction is combined in a weighted manner, giving more importance to model that perform better on training data.


3. Stacking
* it involves three stages.
	* Create base model: choose set of diverse base model and train each model on training data like indvidual.
	* Use bsae model prediction: Use the base model for prediction on validation data and this prediction will become the new feature.
	* Create meta-model: create meta-model that works on predictions generate by base models. The meta-model learns to combine these base model's predictions to optimize the overall performance.
* One's the meta-model is trained use it as final outcome.

4. Blending
* Unlike bagging, blending involves use of multiple different models and the dataset feature can be same or not. the combining can
* Train a blending model on training dataset, the prediction of model's is use as meta-features then we train a meta-model(blender or meta-learner) on this meta-feature.
* Here base models are machine learning models and meta model is a linear model(linear regression or logistic regression) that blends the predictions of the base model.

5. AdaBoost
* it is the extension of blending there we give more importance to model having more weight, here we assign more weight to model that missclassify the data so that algorithm can boost the model that misclasssify data.
* Adaboost itratively trains a series of weak learners on the training data. Each weak learner focuses on correcting the mistakes made by the previous ones.
* after each iteration weak learner's performace is evaluated. missclassfifed weak learner's are given higher weights while correctly classified are given lower weights.
* The final prediction is obtained by combining the predictions of all the weak learners.


### difference between stacking and blending
* the main diffrence between staking and bending is their training meta-model training appraoch.
* in stacking
For each fold
  * Train the base models on the remaining folds.
  * make predictions for only current fold using the base model.