Genetic algorithm solves both constrained and unconstrained optmization problems that is based on natural selection, the process derives biological evolution.

1. Initialization:
In the first generation, a population of candidate solution is randomly generated.
Each Candidate solution is repersented a string of genes, where each gene corresponds to a potentail solution to the problem being optimized.

2. Selection:
The selection operator determines which individuals from the current population will be choosen to create the next generation.
Selection methods can be based on fitness proportionate selection, tournament selection or other techniques. The goal is to favour individuals with better fitness.

3. Crossover:
Crossover is the process of combining two parent solution to crreate one or more offspring solutions.
This operator mimics genetic recombination in nature. One-point crossover, two-point crossover, and uniform corossover are commonmethods for generating offspring.

4. Mutation:
Mutation introduces random changes into the genes of individuals from the current population will. It helps maintan diversity in the population and can occasionaly introduce new, potentially better solutions. Mutation typically involves randomly flipping or altering genes with a low probability.

5. Replacement:
The replacement operator determines which individuals from the current population will be replaced by the newly generated offspring. Elitism is often used to ensure the best solution from the current genration preserved in the next geneartion. 

6. Termination:
Termination conditions determine when the genetic algoritms stops.
Common terination conditions include reacinf a maximum number of generations, finding a solution of sufficient quality or running out of compuational resources.