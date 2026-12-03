# Color Models
Color Model also called color space or color system, is to provide a standard that is accepted universally.
Most color models in use today are oriented either towards hardware or towards application. Color model is a repersentation of colors in co-ordinate system within each color is repersented by a single point.

1. The RGB color model
* The colour are repersented in the form cube.
* all values of RGB is assumed to be range [0, 1].
* In RGB colour model Red, Green, and Blue colour are repersentd on the x(1, 0, 0), y(0, 1, 0), and z(0, 0, 1) axis(not necessary, any of three color can be on any axis).
* The secondary colour componenets Cyan, Magenta and Yellow are repersentd on (0, 1, 1), (1, 0, 1) and (1, 1, 0).
* The white color is repersented at point (1, 1, 1) and the gray scale lies on the line joining point (0, 0, 0) and (1, 1, 1).


2. CMY and CMYK model
* Most device that deposit colour pigments on paper such as colour printers and copiers requires CMY data and performs RGB to CMY assuming the RGB color values has range [0,1].
* Surface coated with pure cyan doesn't reflect red colour C = 1 - R. Similarily pure magenta does not reflect green and pure yellow does not reflect blue colour.
* Red + Green = Yellow
* Red + Blue = Magenta
* Blue + green = Cyan

* To produce black we can equally mix ammount of cyan, magenta and yellow but it provides the muddy black. To use true black we use a speprate black colour.

		[C] = [1] - [R]
		|M|	= |1| - |G|
		[K] = [1] - [B]

3. The HSI model
* RGB, CMYK model are not well suited for describing colours in terms that are practicle for human interpretation because we do not think of colour images as being composed of three primary colour images combine to form one single image.
* When human views a color object we describe it by hue, saturation and brightness here Hue is a colour attribute that describes pure color like green, yellow, orange etc. whereas saturation is described as colour diluted with white colour. brightness is asubjective descriptor that is impossible to measure equally for everyone but we can sense brghtness as intensity of colour the more of colour intensity the more is brightnes and vice versa.
* The HSI tool is an ideal tool for developing image processing algorithm perfect for human eye.
* To see HSI colour from RGB cube we draw a traingular plane in cube from white to black and any of one colour component(primary or secondary) then verticle axis detemines saturation and intensity while rotation of plane changes the Hue.
* In the plane primary colors are seprated by the 120 degree and secondary colours are seprated by 60 degree from primary colours.

		H = Q     if B <= G
			360-Q if B > G
			
		S = 1 - 3/(R + G + B)
		
		I = 1/3 * (R + G + B)
		
		Q = cos^-1( 1/2*[(R-G) + (R-B)] / [(R-G)^2 + (R-B)(G-B)]^1/2 )

