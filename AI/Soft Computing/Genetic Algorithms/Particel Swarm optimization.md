# Particle Swarm Optimization

Particle swarm optimization is a nature-inspired optimization algorithm that is used to find approximate solutions to optimization and search problem. inspired by the social behaviour of birds flocking or fish schooling.

It is population-based optimization technique where group of potential solutions called particles, move through the search space to find the best solution. Each particle repersents a potential solution to the optimization problem and maintains its own position and velocity in the search space.

There are two main operator in POS
1. Particle position
2. Particle velocity


## Algorithm:
1. Initialization:
Create some random population(particle) according to problem range and assigns each particle it's initial position and velocity.

2. update particle velocity
update the velocity of particle according to equation

	Vi_t+1 = W*Vi + C1*U1_t(Pb - Pi_t) + C2*U2_t(Gb - Pi_t)

where
Vi_t: Velocity of ith particle
Vi_t+1 : updated velocity of ith particle
W: inertia weight
C1, C2:: random constant between o to 1
U1: Cognitive constant
U2: Social Constant
Pb: personal best position
Gb: Global best position


3. Update Velocity:
update the position of particle according to equation

	Pi_t+1 = pi_t + vi_t+1

where
Pi_t: Current position of ith particle
Pi_t+1: updated position of ith particle

4. Evaluate Position
Change position if next position is better then previous one.

	z = f(x,y) = sin^2(x) + sin^2(y) + sin(x)*sin(y)

5. update the personal and global best
These values are change based on Domain knowledge, Grid search or random search, Adaptive, Benchmark.

6. Termination
Continue the step 1 to 5 until you reach a termination criterion is met for eg. a staisffactory solution


## Aplications
1. Energy-Storage optimization
2. Visual effects in movies
3. Structure design
4. Function Optimization
5. Game playing
6. Antena design
7. Neural Network Training
8. Image rocessing