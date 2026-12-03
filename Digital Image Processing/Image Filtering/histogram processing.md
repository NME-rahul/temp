# Histogram Processing
* The histogram of a digital image with intensity levels in the range [0, L-1] can be defined as p(rk) = nk/n where rk is defined as total number of pixel of kth level intensity and divided by total number of pixels in image p(rk) is the probaility rk.
* The histogram of digital image is H(rk) = Σ p(rk) where k ranges k=0,1,2,..., L-1.
* The histogram plots intesnity level rk at the horizontal axis and probaility of their occuring on vertical axis
* If an image is too dark then the whole histogram will located at the left side of the plot and if the image is too light then the histogram will located at the right side of the plot.

* Histogram are the basis for numerous spatial domain processing techniques.
* Histogram is useful in other image processing applications such as image compression and segmentation. they are simple to calculate and econoimc to hardware.


# Histogram Equalization
* The histogram of an digital image can be discontinious at some places due to sudden High change in probability of ith intnsity level(spike), the process of making the historam continious is called histogram equalization.