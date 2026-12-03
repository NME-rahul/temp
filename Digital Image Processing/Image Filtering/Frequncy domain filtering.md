# Image processing in frequncy domain
1. Obtain the padding parameter, typically P = 2N and Q = 2M, given the image of Size MxN.
2. Apply the zero padding at the  growing region of image to form an output image fp(x,y) of size PxQ.
3. Multiply the image fp(x,y) by (-1)^x+y where x and y are co-ordinate of the images pixels.
4. Compute the Discrete Fourier Transform of the image fp(x,y) to form F(u,v).
5. Generate a symmetric filter function H(u,v) of size PxQ with center co-ordinates (p/2, Q/2) and form G(u,v) = H(u,v)F(u,v) using array multiplication.
6. To obtain the processed image perform inverse Discrete Fourier Transform(IDFT) on the G(u,v) and take only real part then multiply it by (-1)^x+y to center the transform.
7. Obtain the final processed image g(x,y) by extracting MxN region.


There are only three filter
1. Low pass filter: Low pass filter removes the high frequency components by keeping low frequency componenets. it is used to smoothing the image.
	
		G(u,v) =  F(u,v)H(u,v)

2. High pass filter: High pass filter removes the low frequency components by keeping high frequency components. it is used for image sharpening. it used to sharpen the the image by attenuating low frequency components.
	
		H(u,v) = 1 - H'(u,v)
		
		where H(u,v) is the fourier transform the high pass filter
		and H'(u,v) is the fourier transform the low pass filter
		
3. Band pass filter: Band pass filter is hybrid of both low pass filter and high pass filter. it removes high frequency components for higher order values and removes low frequency components for lower order values. Band pass filter is used to enhance the image while reducig the noise at the same time.