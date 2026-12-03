## Virtualization Mechanism

1. Full virtualization

Full virtualization refers to a virtualization technique that allows multiple operating systems to run on a single physical machine concurrently. In this approach machine are unaware of the underlying physical hardware and the hypervisor provides an emultion of the entire hardware environment, including the CPU, memory, storage and I/O devices. Full virtualization is particularly useful when running multiple operating systems that are not specifically modeified for virtualized environments.


2. Para-virtualization

Para-virtulaization is virtualization technqiue that involves modifying the guest operating system to be aware of the virtualiation layer. unlike full virtualization, para-virtualization requires changes to the guest operating system to use a specialized API provided by the hypervisor. This allows guest operating system to communicate directly with the hypervisor, improving performance.

3. Hardware-assisted virtualization

hardware virtualization, is the foundation of virtaulization technology. It involves the use of hypervisor, which is a software layer that creates and manages the virtual machines on a physical server. The hypervisor is responsible for allocating hardware resources to virtual machines, ensuring that each virtual machine operates independently of others.