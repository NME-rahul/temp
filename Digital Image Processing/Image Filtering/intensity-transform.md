# Common Intensity Transforation Function

1. Image negation: This reverse the grayscales of an image. making dark pixels whiter and white pixels darker. 
	
		s = L - 1 - r

2. Log Transform: Here C is some constant. it is used for expanding the dark pixel values in an image.

		s = c * log(1 + r)

3. Power-law transform: here c and gamma are some arbitray constants. This transforms can be used for a veriety of purpose by varying the value of gamma.
	
		s = c * r^y 	or 		s = c * (c+e)^y   e is offset

4. Histogram equalization: The histogram of a digital image, with intensity level between 0 and L-1 can be defined as p(rk) = nk/N where rk is defines number of pixels of kth gray level and divided by total number pixels in image. p(rk) is the probaility of rk. The histogram of digital image is H(rk) = Σp(rk) where k=0,1,2,3...,L-1. The histogram plots intensity level rk at the horizontal axis and probaility of their occuring on vertical axis.
