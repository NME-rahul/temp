Types of filtering on the basis of linearity
-> Linear
-> Non-linear

## Classification
1. Smoothing Spatial filter: Smoothing spatial filter is used for blurring and noise reduction in the image. Blurring is pre-processing steps for removal of small details and noise and Noise reduction is acomplished by blurring.

**Types of Smoothing spatial filter**

1. Mean filter(linear filter): Linear spatial filter is simply the average of the pixels contained in the neighbourhood of the filter mask. The idea is replacing the value of every pixel in an image by the averaging the neighbourhood pixel define by the filter.
a. averaging filter: it used in reduction of the detail in image. All coefficients are equal.
b. Weighted averaging filter: in this, pixels are multiplied by different coefficients and center pixel is multplied by a higher value than average filter.

2. Order Statistics filter(Non-linear): It is based on the ordering the pixels contained in the filter area of image. it replaces the value of the center pixel with the value determined by the ranking result. Edges are better preserved in this filtering.
a. Minimum filter: 0th precentile filter is the minimum filter. the value of the center is replaced by the smallest valiue in the window.
b. maximum filter: 100th percentile filter is the maximum filter. The value of the center is replaced by the largest value in the window.
c. median filter: Each pixel in the image is considered. First neighbouring pixels are stored and original values of the pixel is replaced by the median of the list.

2. Sharpening Spatial filter: It is also known as derivative filter. The purpose of the sharpening spatial filter is just the opposite of the smoothing spatial filter. It's main focus in on the removal of blurring and heighlighting the edges. it is based on the first and second order derivative.

First Order derivative
-> must be zero in flat segments.
-> Must be non-zero at the onset of grey level steps.
-> Must be non zero along ramps.

	f' = f(x+1) - f(x)

Second Order derivative
-> Must be zero in flat areas.
-> Must be zero at the onset and end of a ramp.
-> Must be zero along ramps.

	f'' = f(x+1) + f(x-1) - 2f(x)


