# Optmizing deep learning model's hperparamters using evloutionary algorithm

1. Define the Hyperparamet search space
* specify the parameter you want to optimize for example learning rate, batch size, number of layers, number of neuron at each layer etc.
* Define range of set of possible values for ech hyperparametr to form search space.

2. Define the evaluation function
* Create the function that evaluates ther performance of neural network on formed set of hyperparameters. This can involve training model.
* choose a performace metric(accuracy, loss, f1-score) that the algorithm will aim to maximize or minimize.
* The evaluaion function will return a fitness score.

3. Initialize the population
* Generate an initiaal population of individuals of hyperparameters within range.
* this can be generate randomly.

4. Evloutionary algorithm loop
	* Selection: select subset of individuals from the current population according to their fitness score. having high fitness score the chance being selected is increased.
	* Crossover: create a new offspring by combining(can be any method of combining) selcted parent(subset).
	* Mutation: introduce some random changes in the some indviduals to explore new regions of the search space.
	* Evaluation: evaulate the fitness score of newly created offsprngs.
	* Replace: replace the old population by cobined set of parents and offspring.
	
5. Select the best Hyperparameter
* after evolutionary algorithm, select the indivduals(set of hyperparameters) with the highest fitness score.

6. Train and evlauate the model
* train the model using best hyperparameters on the entire dataset.
* evlauat the model performance on the vaalidation dataset to ensure it's effectiveness