# Evloutionary algorithms
 Evolutionary algorithms belongs to a class of algorithms where aglorithms are inspired by the natural laws to mimic certain behaviour as well as evlutionary traits of the human genome. These algorithms are not inspired by just natural behaviour of human but also animals as well.
 
## Metaheruistic
 Metaheruistic is derived from two greek words, Meta meaning "one level above" and heuriskein meaning "to Find".
 Particle Swarm Optimization
 Ant Colony Optmization
 Artificial Bee colony
 
 
## Ant-Colony Search
Background-

Ants moves from there nest in search of food in the shortest possible path. initially, ants start to move randomly in and open-ups muplitiple routes from nest to the food source. Now based on quality and quantity of the food, ants carry a portion of food back with necessary pheromone concetration on its return path. The Path is determined by the concentration of phermone and evaporation the higher the concentration the higher the chance to be select or higher the evaporation rate lower the chance to be select.


The Whole scenario can be be seen as through weighted graphs where 

* The ant colony and the food source act as vertices.(Vsource, Vdestination)
* The path serve as the edge and the peromone values are weights associated with edges.(E1,E2),(R1, R2)
* And L1, L2 is the length of the path.
* ants start with same probabiltiy for each path.

Algorithm

1. Update Pheromone value acccording to path

		Ri = Ri + k/Li
	
i=1,2 and k serves as a model parameter.
The shorther the path higher the pheromone added.

2. Evapration rate of pheromone

		Ri = (1 - 𝑣) * Ri
		𝑣: (0, 1], that regultes the phermone evaporation

choose any of two for phermone updation

At each iteration ants are places to sorce vertex Vs and in search of food moves from Vs to Vd and update their phromne after reaching destination the condict their return trip and reinforce their chosen path based on step 2.