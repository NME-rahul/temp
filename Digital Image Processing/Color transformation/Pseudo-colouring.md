# Pseudo Colouring
* pseudo color or false colour in image processing is the process of converting a gray scale image into a colour image by assigning appropriate values to gray scale values.
* The principle use of pseudocolors is for human visualization and interpretation of grey scale events in an image, one of the principle motivation for using colour is that human eye can see thousands of shades of a colour and intensities compare to only few shdes of grey.

# intensity slicing
* Intensity slicing is a tehnique in image processing to convert a gray scale image into colour image.
* Consider an image as 3-D function.
* in this technique the slicing plane slice intensity axis and one colour is assigned to pixels that are upper side of plane and another colour to the lower side of plane to form binary colour image.
* To convert a grey scale image into colour image, slice the intensity with multiple planes.

let's assume the intensity plane has grey level in range [0, L-1]. suppose P planes are used to slice the intensity axis defined as l1, l2, l3, ..., lp the P planes divides the axis in the P+1 levels intervals v1, v2, v3, ..., vp+1. then appropriate colours are assigned to the pixels lying in thex particular interval.
