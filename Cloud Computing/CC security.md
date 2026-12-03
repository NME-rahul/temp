## Security architecture of CC

Cloud Security Architecture is a framework that includes all of the technology and software required to safeguard inforamtion, data and applicatios.

A particular layer defines the boundary between the responsibilities of service provider and customer.

Cloud Security Alliance(CSA) stack model defines the boundaries between service layer and shows how different functional units relate to each other.

![](https://www.tutorialspoint.com/cloud_computing/images/cloud_computing-csa_stack_model.jpg)


**Key points to CSA model**

* IaaS is the most basic level of service with PaaS and SaaS next services.
* Moving upward, each of the service inherits capabilities and security concerns of the model beneath.
* IaaS provides the ifrastructure, PaaS providing platform development environment, and SaaS provides operating environment.
* IaaS has the least level of integrated functionalities and integrated security while SaaS has the most.
* This model describes the security boundaries at which cloud service provider's responsibilities end and the customer's responsiblities begin.
* Any security mechnaism below the security boundary must be built into the system and should be maintained by the customer.


**Data Security**

* Access Control
* Auditing
* Authentication
* Authorization 