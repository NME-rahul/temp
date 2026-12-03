# Region-Based Segementation

* segmentation may be regarded as spatial Clustring.
- clustring in the sense that pixels with similar values are grouped together nad
- spatial in that pixel in the same category also form a single connected component.


## Approaches
### 1. Region Growing(Botom-up approach)
* Region growing is a procedure that groups pxels or subregions into larger regions.
* The simplest of these approaches is pixel aggregation, which starts with a set of seed points and appends the neighbouring pixels that have similar properties(such as gray level, texture, colour, shape) with seed pixel.
* Region growing based techniques are better than the edge-based technquues in nosiy images where edges are difficult to detect.

Explanation-
------------
let's suppose we havewe have matrix of image and we choose a random pixel as seed pixel(we doesn't choose in practicle world it can be decided by choosing a pixel that may form cluster) and define a threshold value as pixels having value less then or equal to the seed pixel's tthreshold value will be consider as a part of cluster.

Image
34  45  56  67  98
65  12  0   33  11
44  45  23  27  21
 5   0  19  76  43
 
 seed pixel = 27(we can choose set of seed pixel)
 threshold value = seed pixel ± 6
 
 neigbouring pixels = 23, 33, 21
-> so these pixel are near the seed pixel sharing same properties, grouped together to form cluster.


f(x,y): input image array
g(x,y): seed array containing 1s(seed) and 0s
q(x,y): predict


q = True, if the aboslute difference between the seed and pixel at (x,y) is <= T
	False, otherwise


### 2. Region split-and-merge(Top-down approach):-

a. splitting-
* variance of the whole image is calculated, if the variance exceeds the specified limit then the image is subdivided into four quadrants.
* again calculate the variance of each quadrant if the variance of any of these quadrants is exceeds from specified limit then quadrant is further subdiided into four parts.
* perfrom this steps recursively until you found variance less then the specific limit.

b. merge
* next step is merging, involves quadrants having common edges but after merging the newly formed quadrant doesn't have variance greater then specified variance.
* once merging is done we will get a segmented region.



![quadtree](https://opendsa-server.cs.vt.edu/ODSA/Books/CS3/html/_images/PRexamp.png)