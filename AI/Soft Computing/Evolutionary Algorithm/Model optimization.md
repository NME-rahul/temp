# Plasticity in Neural Network

Neuroplasticity is the brain's abilty to rewire itself in respoense to learning and experience. it allows to learn new things throughout their lifetime. when we learn something new, the brain makes stronger connections between neurons. These changes in neural conncetions are called neuroplasticity.

As we get older, important memories solidify and skills become stronger and more accessible. This is because the brain is constantly rewiring itself and modifying connections.

Plasticity refers to the ability of a neural network to adapt and change it's connections(weights) based on the input it recieves. Plasticity is often implemented through learning algorithm such as gradient descent.

		Wnew = Wold - 𝜶*error

# lifelong Learning

Lifelong learning is the ability of a system, such as machine learning model, to continous learn and adapt to new tasks or data throughout its lifetime. it involves preserving previosuly learned knwoledge while acquiring new knowledge.

In lifelong learning their is a tradeoff between plasticity and stability(preserving old knowledge). One common approach is to use techniques like Elastic Weight Consolidation(EWC) or Progressive Neural Network(PNN).

EWC introduces a regularization term in the loss function to prevent the model's important weights from cahnging too much when learning a new task.

	Loss = Task-specific-loss + 𝝀 Σ 1/2 Fisher-information(Wi)(Qi - Qi,0)^2
	where 𝝀 is regualrization parameter
	Qi: is the weight of ith neuron
	Qi,0: is the initial weight
	Fisher-information measures the sensitvity of the loss to changes in weights

Imagine a neural network that has learned to classify images of cats anf dogs. Now, it needs to learn to classify birds. Lifelong learning techniques like EWC would help it to adapt to the new task without forgetting what it knows about cats and dogs.


### Difference between lifelong learning and plasticity
* plasticity is a subcomponenet of lifelong learning. Lifelong learning encompasses the broader concept of continue learning over the lifetime of a system, while plasticity focuses specifically on the adaptability and change of neural network parameters.

* in lifelong learning we have to focus on the keeping safe of old knowledge while learning new knowledge whereas in plasiticty we don't need to care about knwoledge, system just update the pararmeters according to new data.


# No-free lunch theorem(NFL)

According to the theorem, all optimization techniques perform equally well when their results are averaged.

The No-free lucnh theorem is theoritical conclusion that all optimization methods are equally effective. it state that there is no model that works best for every situation.


The NFL theorem applies to finite spaces and algorithms  that do not resample points. All algorithm that search for extremum of a cost function, perform exactly same when averaged over all possible cost function.


#  Lamarckian learning

Lamarckian learning is a concept in machine learning and artificial intelligence ispired by the Lamarckian theory of evolution. It suggests that acquired knwoledge or traits during an individual's lifetime can be passed down to future generation. In the context of machine leraning are subsequent iterations of a learning algorithm.

Lamarckian leaning states that, during training acquired knowledge, passing this knowledge to it's descendants or future versions of the model can imporve its performance.


Overview:
1. Initial Model: start with initial machine learning model or agent.
2. Training: train the model on a task and gather experience and knwoledge about that task.
3. Knwoledge Transfer: After training, save the acquired knwoledge learned durig training.
4. Replication: create a new mmodel or agent, initialize it with the saved knwoledge from the previous model.
5. Further traning: train the new model on the same or related task, allowing it build upon the knowledge inherit from the previous model.