# Colour Transforations
It deals with processing of colour components of a colour image within a context of single colour model.
		
		g(x,y) = T[f(x,y)]
		
## Colour Complemetns
* The Hues, directly opposite to one another on the colour circle are called clour complements.
* Colour complements are useful for enhancing detail that is embedded in dark-region of colour image, particular when the regions are dominenet in size.
For example Red's of the colour image transformed to cyan's in the compliment.

				 Red			
						
	Magenta		  |		    Yello	
				  |			
				  |
		Blue	  |			Green
		
				 Cyan
				 

## Colour slicing
* Highlighting a specific range of colours in an image is useful for seprating objects from their surrounding.
The Basic idea is either
1. Display the colours of interest so that they stand out from the background.
2. Use the region defined by colours as mask for further processing.


colour slicing are more complex, requires each pixel of every colour component need to be transformed.

## Tone and colour correction
Modifing image tone normally are selected iteratively. The idea is to adjust experimentaly image's brightness and contrast to provide maximum detail over a suitable range of intensities. The color themselves are not changed.
In RGB and CMYK, all three color components have smae transformation function. In the HSI color space only the intensity component is modified.
One thing to remember during tonal and color correction  is that transformation are developed, refined and evaluated on mointers, it is necessary to maintain a maintain high degree of colour consistency between the moniter and used and the evetual output devices. and before correcting color mbalance, tonal imbalance first correct.
color model for color mangement CIE L*a*b* also called CIELAB.
