# Artificial Bee Colony
This algorithm is inspired by the bee colony to optmize the given problem solutions such as parameters of neural network or any mathmatical equation. ABC algorithm have three main phases.

1. Employed bee: these bees searchs for the new food in it's neighbourhood food source. if the new food source is richer, the abandons its current food sources.

2. Onlooker bee: onlooker bees waits in the hive and select food soucres on the information shared by the employeed bees. bees are more likely to select food sources that are richer.

3. Scout bee: scout bees are unemployed bees that randomly search for new food sources. this phase ensure that the algorithm does not get trapped in local optima.


let's understand the algorithm while going through the example

find the local minima of f(x) = x^2 + 2x in the range[-5, 5]

1. Randomly initialize the population within range of the problem.
	* let the random population is [-5, 3, -1, 0, 2, 5]
	* calculate each potential solutions fitness value(in most casese fitness function will be the problem itself/how it's solved trivialy). fitness score: [15, 15, -1, 0, 8, 35]
	
2. the second step is employed bees, they will search in neighbourhood of the current solution and choose if it's get better solution otherwise keeps current.
	* new_solution = old_solution + small_random_change
	* let's take first value from the population and add some random change.
		* new_solution = -5 + [-0.5, 0.5], take any random value within range, remember don't change the employed bees random search space once you set it but you can change it in next iteration or based on your knowledge. 
		* the new solution: [-5+0.2, 3+0.3, -1+0.1, 0-0.4, 8+0.5, 5+0.2] => [-4.8, 3.3, -0.9, 0.6, 8.5, 5.2]
	* now evalulate the fitness score of new population. fitness score: [13.44, 17.67, -0.99, 1.56, 88.65, 37.44]

3. the third step is onlooker bees, which choose the best fitnees value(lowest in this case) or they can choose range or set of values.
	* here we are choosing only one bee which is in this case is -0.9.
	
4. Now Scout bees generates the randomness in the algorithm to explore potential solution and try not to catpure only local optima
	* here in this case we don't have scout bees, beacuse the problem is very easy and efficient.
	
5. repeat the step 1 to 4 until you reach stop crietrion or maximum number of iteration.
	* in this case once you stop finding lower then previous values.