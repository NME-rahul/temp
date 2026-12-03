## Level of virtualization

1. Instruction Set Architecture(ISA) level
2. Hardware level
3. OS level
4. Library support level
5. User-Application level

1. ISA level: ISA defines the set of instructions and their format that a computer's central processing unit can execute. ISA helps to interact software with the computer's hardware, enabling software developers to write programs without needing to know the underlying hardware details, like.
	* Instruction set
	* Data types 
	* registers
	* Addressing modes
	* Control flow
	* Exception handling
	* I/O instruction
	* instruction pipelining
	* Compatibility

2. Hardware level: This approach generates a virtual environment for a VM. The process manages the underlying hardware through virtualization. The idea is to virtualize a computer's resources, such as its processors, memory, and I/O devices. The intention is to upgrade the hardware utilization rate by multiple users concurrently. Xen hypervisor has been applied to virtualize x86 based machine to run linux or other guest OS applications.

3. Operating System level: This is an abstraction layer between traditional OS and user applications. OS-level virtualization creates isolate containers on a single physical server and the OS instances is use to utilize the hardware and software. The container behave like a real servers. OS-level virtualization is commonly used in creating virtual hosting environment to allocate hardware resources among a large number of mutually distributing users.

4. Library Support level: Most applicaions use APIs exported by user-level libraries rather than using lengthy system calls by the OS. Virtualization with library interface is possible by controlling the communication link between applications and the resst of a system through API hooks. The software tool WINE has implementes this appraoch to support windows applications on the UNIX. Another example is the vCUDA which allows apllications executing within VMs to leverage GPU hardware hardware acceleration.

5. User-Application level: Virtualization at the application level virtualizes an application. On a traditionl OS, an apllication often runs as a process. application-level virtualization is also knwon as process-level vistualization. The most popular approach is by using High level language.
