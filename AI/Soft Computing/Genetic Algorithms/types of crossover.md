1. One-Point Crossover
* In one-point crossover, a random point along the chromosome is selected.
* The genes to the right/left of this point are swapped between the parents to create twi offspring.

eg in traveling salesmen problem with vertices[A, B, C, D, E] we have selected two to genes(path) A->B->D->E->A and A->D->E->C->A.

generate random number 3, now from point 3 swap their path, swaping can be done left or right(based on knowledge).

A->B->D->C->A		A->D->E->E->A
these two will be our new offspring after crossover


2. Two-Point crossover
* it is a extension of one-point crossover.
* Instead of one, generate two random number swap the genes accroding to these two points.

eg taking the same example, we have used above

path1: A->B->D->E->A 
path2: A->D->E->C->A

let, two random number are 2 and 4, swap vertices after 1 and 3, in between them

new ofspring: A->D->D->C->A
new ofspring: A->B->E->E->A

3. Multi-Point crossover
* it is the same as one-point and two-point crossover but instead of genrating one and two random number respectively it generates multiple random numbers.

4. Unifrom crossover
* in uniform crossover, each gene is selected from one of the parents randomly with equal probaility. this creates a mix of genetic from both the parents.

5. Order Crossover(OX)
* OX is used for permutation-based problems.
* it selects a random segments from one parent and fills in the remaining positions with the elements in other parent, preserving th order.

eg. In traveling salesmen problem with vertices[A, B, C, D, E] we have selected two to genes(path) A->B->D->E->A and A->D->E->C->A.

a. select a parent randomly and take a random segemet of it. let we have selected the chromosome A->B->D->E->A and segment D->E.
b. now replace the segment D->E in other chromosomes A->D->D->E->A


6. Edge Recombination crossover(ERX)
* ERX is specialy designed for the traveling salesmen problem.
* It Constructs offspring by considering the common edges between two parents tour's and iteratively selecting the next city based on the edges availability.
* it aims to create offspring with a minimum number of conflicts.

7. Partially Mapped crossover(PMX)
* PMX is also used for permutation based problems.
* it maps a segemnts of one parent's chromosome to the corresponding segement of the other parent's chromosome while preserving the order to the mapped elements.

eg: If A=123456789 and B=987654321
a. select a random segment from both let, 3456 and 7654
b. swap these segments, resultant,  127654789 and 983456321