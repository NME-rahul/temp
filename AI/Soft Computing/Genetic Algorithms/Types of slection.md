1. Roulette Wheel Selection
* Let Fi be the fitness of individual i.
* Normalize the fitness value to create a probability distribution

		Pi = Fi/ΣFi

* Generate a random umber R between 0 and 1
* select the indvidual i such that 
	
		Σ(j=1 to i)pj >= R

ex. let [34, 76, 23, 15] be the fitness value of fuction

p(34) = 34 / (34 + 76 + 23 + 15) = 34/148 = 0.2297

p(76) = 76/148 = 0.1535
P(23) = 23/148 = 0.1554
p(15) = 15/148 = 0.1013

2. Tournament Selection
* select a random subset of indivduals from the population.
* Compare their fitness value and choose the indviduals with the highest fitness as the winner.

eg. if [8, 12, 6] is the fitness values then [8, 12] will be the selected parents.


3. Rank-Based Selection
* Rank individuals based on their fitness with 1 being the best rank and N being the worst(in population size N).
* Calculate the rank individual using the formula.

		pi = 2i / N(N+1)

eg. if [14, 34, 45, 23] is the fitness value score 
 N = 4
 
rank(14) = 2*1 / (4(4+1)) = 2/20 = 0.1
rank(34) = 2*2 / (4(4+1)) = 4/20 = 0.2
rank(35) = 2*3 / (4(4+1)) = 6/20 = 0.3
rank(23) = 2*4 / (4(4+1)) = 8/20 = 0.4

4. Stochastic Universal Sampling(SUS)
* Similar to roulette wheel selection, but instead of generating a single random number, generate k evenly spaced values between 0 and 1.

eg. Fitness values are [20, 15, 10, 25, 30] and you have to select k = 3 individuals from population

a. calulate the total fitness ΣF = 20 + 15 + 10 + 25 + 30 = 100
	[20/100, 15/100, 10/100, 25/100, 30/100] => [0.2, 0.15, 0.1, 0.25, 0.3]

b. calculate the pointer sepration Psep = 1/3 = 0.33
c. generate a random starting number R = 0.1
  * First pointer 0.1 + 0.33 = 0.43
  * second pointer = 0.43 + 0.33 = 0.76
  * third pointer = 0.76 + 0.33 = 1.09
  
d. select those numbers which are closer to these pointers.

solution [30, 25, 15] are the values which are more closely to them.


5. Boltzmen selection
* Introduces a temperature parameter T that controls the selection
* calculate selection probailities using boltzmen distribution formula where Fi is the fitness score of ith object.
	
		Pi = e(Fi/T) / Σ(j=1 to N) e(Fj/T)
		T : used to control exploration and exploitation within population
		Lower T leads to exploitation
		Higher T leads to exploration

* as T decreases the probability of selecting indivviduals with higher fitness increases.
