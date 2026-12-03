## Logistic Regression

* If we want to use a Linear Regression model for solving classification problem.
* It converts the prediction into binary prediction using function $$P(y_i) = \frac{1}{1 + \exp{z}}$$.
* Instead of MSE as cost function we use log-loss $$L = y_i*\log{P(y_i)}+(1-y_i)*\log{1-P(y_i)}$$
* The rest of the procedure is same as simple linear regression.

**Why do we use log loss?**

* log is commonly used cost function for binary classfication. 
* It provides a continious and differntiable measure of the model's performace, making it suitable for optimization algorithms.
* log loss penalize  confident and incorrect prediction more heavily, incentivizing 