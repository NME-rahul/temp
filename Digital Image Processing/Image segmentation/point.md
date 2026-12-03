## Point Detection

* these features are usaully defines as regions in the image where there is significant edge strngth in two or more direction.
* The point is detected at a location (x,y) in image where the mask is enetred.

##### There are two approaches
1. Naive approach
* apply a mask over the image
* apply thresholding, here 8 is threshold value

-1 -1 -1
-1  8 -1
-1 -1 -1


2. Better approach

* let us assume that fx anf fy denote the partial derivative of the image f.
* Assume a corner p and a neighbourhood, Q of p.

corner 

c = Σ [fx]	[ fx fy ]
	  [fy]	  
* To identify the presence of corner is to look eignvalues of c.
		* The eignvectors encode edge directions.
		* The eignvalues encode edge strength.

(1) if the area is a region of constant intensity, both eigenvalues will be very
small.
(2) if it contains an edge, there will be one large and one small eigenvalue (the
eigenvector associated with the large eigenvalue will be parallel to the image
gradient).
(3) if it contains edges at two or more orientations (i.e., a corner), there will be
two large eigenvalues (the eigenvectors will be parallel to the image gradients)