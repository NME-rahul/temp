# Cuckoo search algorithm
In the algorithm, each Cuckoo repersents a possible solution to a problem, and each nest repersents a possible location for that solution. the algorithm is used as optimization, inspired by cuckoo who lay down her eggs in other specie's nest, mimicing the behaviour of cuckoo birds breeding. this algorithm have only one parameter Pa.


let's understand algorithm with the help of example
Find the minimum of function f(x) = 2e^x + 3x in range [-100, 100]


1. Initialization: generate an initial population of solution(cuckoos) randomly and evaluate the populations fitness value.
	* let's say we have 7 cuckoos.
	* random population of cuckoos: [-90, 3, 54, -3, 0, 23, 89]

2. Levy Flight: A levy flight is a random walk with a step size that follows a levy distribution. it helps cuckoos to explore the next nest's position from the current position.
	* choose one cuckoo from the population.
	* the cuckoo determines the step size for its Levy flight from Levy distribution. this levy distribution is characteriszed by the a power-law probaility density fucntion.

			p(x) = (𝝀/2𝛑) * (1/x^(1+𝝀)) where 𝝀 shape determination 𝝀 > 1()

	* cuckoo moves from current position to new position.
	
			X-new = X-Old + step_size*direction where direction is randomly choosen
	
	* let's say that positions solution is
		
			X1-new = 54 + 4*0.3 = 64.8

3. Egg Laying and replacement: after performing levy flight for searching next new nest. the cucko lay down her egg(solution) in the nest if the egg is better then she will replace the egg otherwise not. the probaility of nest's egg is determined by comparing the fitness of the cuckoo's and nest's egg.
	* now it comapres the new positions egg(solutions) and her egg.
	
			f(54) = 5.66x10^23 
			f(64.8) = 2.77x10^28
			
			f(54) < f(64.8)
	* the new position have higher value then old and our goal is to fid minimum so we keep minimum value and didn't replace.

4. Nest abondonment and replacement: in order to maintain diversity and stop changing the solution, some nest's are abandoned. the probability of abandonmnet(very samll) is defined, and nests are randomly selected to be abandont. Abandoned nests are replaced by new random solutions.
	* define the probaility Pa of abandonet the nest let, 0.1.
	* in each iteration, iterate through the nests in the population.
	* for each nest generate a random number between 0 and 1.
	* if the generated vaue is less then Pa then replace the nest otherwise keep it.
	* when the nest is selected for abandonment, replace it with a new random solution and this radnom is generated based on the search space of problem.

5. Termination: Repaeat the step 1 to 4 until you get optimim value or maximum iteration is reached.



		--> geneerate random population 
	    --> choose one cukoo random from population 
	    --> determine cukoo's path by Levy distribution(step size) in random directiom
	    --> find the new position of nest and compare it wtih old nest to choose best
		--> now define the Pa to abondent the nest and assign a random probailty to each solution in population
			if Pa > then solution:
				keep
			else:
				reject
		--> repeat the steps

