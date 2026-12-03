# Image Segmentation
* Point, line, and edge detection are three basic types of discontinuities in a digital image. These discontinities are high frequency components that can be detect using spatial masks.


### 1. Edge Detection:
* Edge detection is an image processing technique for finding the boundaries of object within images.
* It works bydetecting discontinuities in brightness.
* Edge detection is used for image segmentation and data extraction in areas such as computer vision, image processing and machine vision.

#### Why we Use edge detection?
* Reduce unnecssary information in the image while presurving the structure of the image.
* Extract important features of an image sch as corners, line and curves.
* provides visual clues that can help the recognition process.


#### Types of edges
a. Step type
b. Roof
c. Ramp type
d. Ridges

![Typesofedges](https://www.researchgate.net/profile/Vijayarani-Mohan/publication/339551773/figure/fig2/AS:863426553327619@1582868340615/Different-types-of-edges-a-Step-Edge-The-intensity-of-image-abruptly-varies-from-one.png)


#### masks for edge detection
1. Prewitt operator-
* we can only detect only horizontal and vertical edges.

For vertical edges
-1 0 1
-1 0 1
-1 0 1

For horizontal edges
-1 -1 -1
 0  0  0
 1  1  1



2. Sobel Operator
* It is also used to detects two types of edges horizontal and vertical.

For Vertical Edges
-1 0 1
-2 0 2
-1 0 1
 
For Horizontal Edges
-1 -2 -1
 0  0  0
 1  2  1
 
* by using more weights to operator during convo operation can detect more edges.
-1 0 1			-1 -5 -1
-5 0 5			 0	0  0
-1 0 1			 1  5  1



3. Robinson Compass masks
* It is also known as the direction mask. It extract the edges with respect to its direction.
a. North
b. North west
c. West
d. South west
e. South
f. South east
g. East
h. North east

* There is no fixed mask. you can take any maks and you have to rotate it to fnd edges in all the above mentioned directions. Al the masks are rotated on the bases od direction of zero column.

North West				North			North east
 0  1  2				-1 0 1			-2 -1 0
-1  0  1				-2 0 2			-1  0 1
-2 -1  0			    -1 0 1			 0  1 2

West									West
 1  2  1							   -1 -2  -1
 0  0  0							    0  0   0
-1 -2 -1							    1  2   1

South West			South				South East
0 -1 -2				1 0 -1				2  1  0
1  0  1				2 0 -2				1  0 -1
2  1  0				1 0 -1				0 -1 -2


4. KirschCompass masks
* Krish compass kernel is a non-linear edge detector that finds the maximum edge strngth in a few 8 directions.

-3 -3 -3			-3 -3 -3			-3 -3 -3
-3  0  5			-3  0 -3			 5  0 -3
-3  5  5			 5  5  5			 5  5 -3


-3 -3  5								 5 -3 -3
-3  0  5								 5  0 -3
-3 -3  5								 5 -3 -3

-3  5  5			5  5  5				 5  5 -3
-3  0  5		   -3  0 -3				 5  0 -3
-3 -3 -3		   -3 -3 -3				-3 -3 -3

5. Laplacian Operator
* laplacian operator is an second order derivative mask and all the above operators are first order derivatives.
* it is has two types poitive and negative laplacian.

Positive		Negative
0  1  0			0 -1  0
1 -4  1		   -1  4 -1
0  1  0		    0 -1  0

* we can not use both operator on the same image at the same time.
* we apply positive laplacian operator when we have to subtract the resultant image from the original image to get sharpend image.
* similarly negative laplacian operator is used when we have to add the resultant image to the original imaget to get sharpend image.
