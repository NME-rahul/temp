Traditional clustering algorithms like k-means or Hierarchical clustering to group the data points only based on their inherent similarity or algorithm. In Constraint clustering we sightly modify the algorithm and add our constraint(can be a condition or function to satisfy) into it. These additional constraint helps in solving some specific clustering problems or we can get results of our choice.


**There are two tpyes of constraints**
1. Must-link constraints(MLC): 
These specify that two data points must belong to the same cluster. Mathematically if (xi, xj) is a must link constrant, then xi and xj should be in the same cluster.

2. cannot-link constraint(CLC):
These specfy that two data pint cano belong to the same cluster. Mathematically (xi, xj) is a connot-link constraint only if they belong to the different clusters.

