 ## JPEG(Joint Photographic Experts Group)

* it is a lossy compression technique.


Stage 1(Encoding):-

1. First, Convert The RGB color format to YCbCr(Y=luma, Cb=blue difference chroma, Cr=red difference chroma) format.
	* some colors are more senistive to human eyes thus high-frequencies colors so colors of chromium compund like Cb and Cr are less sensitive to human eyes thus can be ignored.

2. We reduce the size of pixel in downsampling.
	* we divide our image to 8x8 pixels and perform forward DCT(Direct Cosine Transformation).
	
3. Then we peform Quantization using quantum tables and compress our data using various encoding method like run-length encoding and Huffman encoding.

Stage 2(Decoding):-

4. it involves decoding our data where we again de-quantize data by referring the quantization table.

5. Then we perform Inverse-DCT to convert it into original pixel.

6. finally, color transformation takes place to convert the image into it's original color format.