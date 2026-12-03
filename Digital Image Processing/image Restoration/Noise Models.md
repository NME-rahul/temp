## Image restoration

* image restoration refers to the process of improving the quality of a digital image, a image can be degraded by various factors such as noise, blur, compression or other.

* If an image is degraded by a function H and the added noise is noise ɲ(x, y) then the reverse process is applied to recover the image.
		g(x,y) = h(x, y) * f(x,y) + ɲ(x,y)
		g(x,y) = degraded image
		* repersents the convolution operation

* it's not practically possible to completely restore the image. The objective of image restoration is obtain the estimate of original image.

## Noise models:-
* The priniciple source of noise in digital images arises during image acquistion and transmission. The performance of imaging sensors is affected by a variety of environmental and mechanical factors of the instrument, resulting in the addition of undesirable noise in the image. Noise in image can generate by transmission medium because there is no ideal channel of transmission.

1. Gaussian Noise:-
* Guassian noise arises in an imagedue to factors such as electronic circuit noise and sensor noise due to poor illumination or high temperature.
		probability density function
		

2. Rayleigh Noise

3. Erlang or gamma Noise

4. Uniform

5. Exponenetial

6. Salt and paper