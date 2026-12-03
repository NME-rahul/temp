1. In Reinforcement learning, during the training time agent learns frrom it's environment for each good result the agent gets reward and for a bad result it get's penalty. we can consider a childern(agent) who learns everything from his family and school(environment) and changes his behaviour(Action) according to feedback he get(reward or penalty). 
The priamry target of the reinforcemnt learning is to explore the environment and maximize the positive reward and improving itself by the experirence. The reinforcement learning is used to achieve long-term goals.

eg. A real life example is your Google search recommendations where every time you are given a recommendation based on what you have searched in the past.

2. When we refer symbolic AI, it means we are talking about old fashioned AI where results are produced based on the complex repersentation of domain knowledge in "if-then" rules for example a rule-based expert system. On the other hand connectionist AI refers to new techniques evolved in this field that try to find the pattern in the data and generalize itself to produce best solution on unseen data for example neural networks, machine learning, genetic algorithms, evolutionary algorithms etc.

3. Generative Adversial Networks are deep neural models comes under the unsupervised learning. A GAN have two main components one is Generator and second is discriminator.
The generator starts with random noise and produce an image as output 
The discriminator then takes output image and try to compare it with original-image(data) and error is produced to improve the generator.

* In real, we can see the webapps like footor that convert an image to its animated form.

a. Data Prepration
* Collect the dataset and prepare it in pair of source and traget domain. for example if we want to translate a person's image into it's animated form then you shoud have both person's image and the coresponding animated image.

b. select and design GAN arcitecture
* Choose and dessign a architecture for image-to-image translation according to quality of data, problem and computation resources you have.

c. loss
* define the loss function, loss function will play an crucial role beacuse according to loss the encorages generator to produce the better images.

d. Train
* Train the GAN on the dataset we have prepared. During training generator aims to generate images and they are capable enough to fool the discriminator. The discriminator's objective is to classify the image correctly.

e. test
* After complition of training, test the model on unseen image(test dataset) and see wether it generates the image in target domain or not.

f. tune hperparameters
* No model gives accurate result in it's first training, you should tune the prameters of model like number of layers, loss function, activation function, neural units etc. to provide to best results and optimize the performance.


4. Deploying AI in the field of healthcare requires tremendous ammount of domain knowledge and health experts. A model needs to provide accurate results, a False-Positive result can risk the patients life.
* There are several challenges comes while building a system.
  a. Image quality: it is the most crucial part, beacuse the medical images are not as clear as regular images, objects are blury form edges. images taken from different places and equipments make difference significant difference.
  b. Availablity: Medical iamges are too costly to obtain, because the equipments required to take it are expensive. The privacy concern of a person. dataset size of Medical images.
  c. Bias: A biased system can leads to persons death. so the dataset must be equvivalent to the population.
  d. Saftey and reliability: AI system must be reiable and safe before they can be used in healthcare.
  
  Ethical Considerations: 
  Privacy and security: AI systems must protect the privacy and security of patient data. This means that the systems must be designed to prevent unauthorized access to data and to protect data from being hacked or stolen.
  Transparency and accountability: Patients have a right to know how AI systems are making decisions about their care. AI systems must be transparent about how they work and who is responsible for their decisions.
  Fairness: AI systems must be fair and equitable in their treatment of patients. This means that they must not discriminate against patients based on their race, ethnicity, gender, or other protected characteristics.
  Accountability: There must be a way to hold AI systems accountable for their decisions. This means that there must be clear procedures for investigating and addressing errors made by AI systems.

5. Suppose we have to build to classification model to identify wether a person has Glaucoma(eye dieases) or not, for solving this problem we can reuse the model available for image classification to save the time and computation resources. In transfer learning we need not to build the entire model from starating we can reuse previosuly trained model on new problem and can adjust it's parameter so that model can adapt the new dataset.

NOTE: remember one thing there is no size fit all technique it requires domain knowledge to tune the parameters. we have to test the model after the changes we have made. Ensembling, cross-validation, random-search, data augmentation, early stopping are some technique to tune the parameter. 

* To solve the problem of glaucoma classification we can use the ResNet-50 or EfficeintNet model and can do some adjustment to fine tune the model like

data preprocessing steps: try to enhance the image contrast and remove bluriness from image. to solve glaucoma problem we 300x300 size is best choice and crop the image from it's optic cup and remove unecssarry features. use adaptive histogram flatteining.

feature extraction: see that convolution operation that is performed by ResNet is extracting the necessary features or not. if not try to adjust kerel size and number of filters.

learning rate: low learning rate is quite useful but too much slow can lead more time in training and high uses of resources. start with fixed learning rate and keep it constant through out the training.

batch size: greater the batch size grater the GPU required. samller dataset provides more stochasticity into optimization process but can lead to nosiy traning.

epcohs: 250 epochs is the ideal for any deep learning task. using higher epochs can extracts more features but can lead stricly follow the pattern in the dataset.

number of neural layers: 3 or 4 neural layer are enough to identify the pattern in dataset using more requires more computation power but there will be no significant change in results. try to make narraow-broader-narrow path for neural network.

activation function: relu is the best choice for faster training and lower computation. i used sigmoid function at the output layer of neural network and keeps relu for rest of the layers.

loss  function: try to change loss function in case if you are using sigmoid for output use bianry-crossentropy or caegorical-crossentropy in case of softmax.

dropout rate: in testing phase we you seeing that the model is working good on training dataset but not test dataset then your model is overfitted it can be because of some biasness in the network we can remove it by turning off some parts of netwrok during training.


6. Ensembling: In ensembling technique multiple models are combined to produce the more accurate result that concern about to learning specific feature of dataset. It uses the advantages of different models and reduce the error in result.

	Bagging(Multiple model, Multiple dataset): In bagging a set of random subset is created with repeating features. This random subset then train onto different model and the prediction is produced by the average.
	
	a. Reduction of variance: baging aims to reduce the variance of a model by training multiple models independentaly on random subset of dataset.
	
	b. Decreasing overfitting: Every model trains on different data so they generate different errors that helps reinforce the model.
	
	c. Enhanced results: The result in bagging is produced by averaging or by the bayesian to improve result quality.
	
	Boosting(Multiple model, Single dataset): In this technique model is trained sequentially where each succesive model focus on error of predecessor model.
	
	a. Sequential improvemet: As the name suggeset boosting, boosts the weak model by the taking care of it's error and improve it in succesivve models.
	
	b. Miscallisified data: Boosting assigns weights to training examples, giving higher weights to examples that are missclassified and lower weight to correctly classified.
	
	c. Enhanced result: Boosting tends to produce highly accurate models, as the ensemble continiously adapts to the training data by the succesive model.
	
	
7. Self-supervised learning is a machine learningappraoch where a model learns from unlabeled data by generating its own labels, rather than relying on manually annotated labels. In self-supervised learning, the primary objective is to design a pretext task, where the model generates surrogate labels from the data itself. These surrogate labels are then used to train the model in a supervised manner. Once the model has learned meaningful representations through this pretext task, it can be fine-tuned for downstream tasks with limited labeled data, which is often expensive to obtain..

NLP Example: Next Sentence Prediction:

Example: Given two sentences, "The sun is shining brightly" and "People are wearing sunglasses," the model predicts whether the second sentence logically follows the first.

Application: This method is especially useful for tasks like document summarization, question answering, and machine translation.

8. Supervised learning: a supervised learning is a machine learning algorithm in which model learns from labeld data. The dataset in supervised learning consist of input-output pairs. supervised learning is used in the classififcation and regression.

   example: spam detection, fraud detection, etc.
 	
   Unsupervised learning: a unsupervised learning is a machine learning algorithm in which model learns form un-labeld data. the primary goal is to discover hidden patterns, group similar datapoints, or reduce the dimesionality of data.
   
   example: behaviour of customers, customer segmentation, anaomaly detection etc.
   
   Semi-supervised learning: It is a hybrid appraoch combines chrachertistics of both technques supevised and un-supervised learning. The training dataset contains both labeld and unlabeld dataset. the goal is to perform supervised learning on dataset and additionaly train the unlabeld data by un-supervised learning to improve generalization.
   
   example: merging clustring and classification algorithm, speech analysis, etc.

9. Scalability:
Challenge: Growing  demand of users, the deployed machine learning system needs to handle increasing workloads efficiently. Scaling up the system can be challenging.
Solution: Implement scalable infrastructure using technologies like cloud computing, containerization (e.g., Docker and Kubernetes), and load balancing to distribute requests across multiple servers.

Latency:
Challenge: Real-time applications require low-latency responses, which can be challenging to achieve when processing complex machine learning models.
Solution: Optimize model inference by using hardware accelerators (e.g., GPUs or TPUs), model quantization (reducing model size),.

Model Drift:
Challenge: Machine learning models can become less accurate over time as the data distribution in the real world changes .
Solution: Implement monitoring systems that continuously track model performance and retrain models with fresh data. 
 