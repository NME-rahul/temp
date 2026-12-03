# Redundancies

## Coding Redundancy:
* Let us assume, a discerte random variable rk in the inerval [0, 1] repersents the grey levels of an image and that each rk occurs with probability pr(rk)

			pr(rk) = nk / n  , 	k=0,1,2,...,L-1 (histogram visualization formula)

* Where L is the number of grey levels, nk is the number of times that the kth grey level appears in the image, and n is the total number of pixel in the image. if the number of bits used to repersent each value of rk is l(rk), then the average number of bits required to repersents each pixel is.

			L(avg.) = Σl(rk)pr(rk) from k=0 to L-1

## Interpixel Redundancy:
* Images having same histogram menas images have same probabilty of occuring a certain color level of pixel is called interpixel redundancies.
* two images can have same histogram because a histgoram shows the probability of occuring all color levels in image.
		p(rk) = Σnk / n where nk = number of pixels having kth color level in image
							 n = total pixels
							 p(rk) = probaility of occuring the kth color level pixels
							 and submission from 0 to L-1 level of colors

* In Order to reduce the interpixel redundecny in an image, the 2-D pixel array normally used for human viewing and interpretation must be tranformed int oa more efficient format. For example, the difference between adjacent pixels can be used to represent an image. If origial image elements can be reconstructed from the transformed dataset, then they are called reversible mpping. 


## Psychovisual Redundancy:

* The brighness of a region, as perceived by the eye, depends on the factor other than simply the light reflected by the region. For example, intensity variation can be perceived bye eye in an area of constant intensity. Such phenomena result from the fact that the eye does not respond with equal sensitivity to all visual inforamtion. Certain information simply has less relative importance than other information. This information is said to be psychovisually redundant.
* it can be eliminated without significantly imparing the quality of image percepttion.
* Human perception of the information in an image noramlly does not involve quantative analysis of every pixel value in the image. In genral, an obserer searches for distinguishing featuress such as edges or textual regions and mentaly combines them into recognizable grouping. the brain then corelates these grouping with prior knowledge in order to complete the image interpretation.
* Psychovisual redundancy is fundamentally different from the reduncanies discused earlier. it's elmination is possible only because the information itself is not essential for normal visual processing.
* Since the elimination of pyschovisual redundant data results in a loss quantiative iformation commony quantization information.
* After elimination of this type of redundancy, the original image can not be reconstructed.