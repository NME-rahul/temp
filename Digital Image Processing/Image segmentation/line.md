## Line Detection
* It is an algorithm that takes a collection of n edges and finds all the lines on which these edge ponts lie.
* The mostly used dectectors are the Hough Transform and Convolution based technique.

eg. Using Hough Transform show thtat points (1,1), (2,2), and (3,3) are collinear find the equation of line

1. The equation of line is y = mx + c

to perform Hough transform convert line (x,y) to (m,c)

c = mx + y

for (1,1)
y = mx + c
1 = m + c

c = -m + 1
if c=0 m=1
if m=0 c=1

do this step for all points

if (x,y)=(2,3) then (m,c)=(1,2)
if (x,y)=(3,3) then (m,c)=(1,3)

2. Plot the graph for mc
* find the intersection point
Intersect point is (0,1)
Then (m,c) = (0,1)

3. The original equation of line is y = mx + c put the values of m and c here
y = x
points (1,1), (2,2) and (3,3) are collinear


#### Convolution-Based Techniques: 
The line detection operator consists of a convolution kernel, tuned to detect the presence of lines of a particular width n, at a particular orientation.

-1 -1 -1		-1  2 -1		 2 -1 -1		-1 -1  2
 2  2  2		-1  2 -1		-1  2 -1		-1  2 -1
-1 -1 -1		-1  2 -1		-1  2 -1		 2 -2 -2