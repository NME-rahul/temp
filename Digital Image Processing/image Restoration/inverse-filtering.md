# Inverse Filtering
* Inverse filtering is the simple a direct appraoch to the image restoration.
* let F'(u,v) an estimate of the transform of the original is simply G(u,v), transform of the degraded image which is divided by the degradation function H(u,v).
	
		F'(u,v) = G(u,v)/H(u,v)			- eq. 1

		G(u,v) = F(u,v)H(u,v) + N(u,v)	- eq. 2
		
		substitue eq. 2 in eq. 1
		
		F'(u,v) = {F(u,v)H(u,v) + N(u,v)} / H(u,v)
		
		F'(u,v) = F(u,v) + N(u,v)/H(u,v)
		
* It tells that even if the degradation function H(u,v) is known the un-degraded image can not be recoverd exactly of the original image beacuse N(u,v) is arandom function whose fourier transform is not known.
* If the degradation has zero or very small, then the ratio N(u,v)/H(u,v) can easliy dominat the estimate of F(u,v).
* one appraoch to get around he zero or small value problem is to limit the filter frequencies near the origin. by limiting the analysis to frequencies near the origin the probability of encountring zero value is reduced.