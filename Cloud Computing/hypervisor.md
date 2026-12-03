### Hypervisors

The hypervisor is also knwon as the VMM(Virtual MAchine Monitor).

The hypervisor supports hardware level virtualization on bare metal devices like CPU, memory, disk and network interfaces. The hypervisor software sits directly between physical hardware and its OS.

The hypervisor provides hypercalls for the guest OSes and applications.

**Depending on the functionality:**

* a hypervisor can assume a micro-kernel architecture like the Microsoft Hyper-V.
* a monolithic hypervisor architecture like the VMwares ESX for server virtualization.

**Micro-kernel hypervisor** includes only the basic and unchanging functions such as physical memeory management, and processor scheduling. The device drivers and other chnageable components are outside the hypervisor.

**A Monolithic hypervisor** implements all the functions(unchangeable components), including those of the device drivers.

Therefore, the size of hypervisor code of a micro-kernel hypervisor is smaller than a monolithic hypervisor.

Most importantly a hypervisor must be able to convert physical devices into virtual resources dedicated for the deployed VM to use.

**Type 1 Hypervisor(Bare-Metal)** runs directly on the host's hardware and provide a layer between the hardware and VMs.

**Type 2 Hypervisor(Hosted)** runs on the top of a host operating system and provide a virtualization layer on top of it.


### Xen architecture

Xen is an open soruce hypervisor program developed by Cambridge University. Xen is a micro-kernel hypervisor. The Xen hypervisor implements all the mechnaism, leaving the policy to be handeled by Domain 0. Xen does not include any device drivers natively. It just provides a mechnaism by which a guest OS can have access to physical devices. As a result, the size of the Xen hypervisor is kept rather small. Xen provides a virtual environment located between the hardware and the OS.

The core components of a Xen system are the hypervisor, kernel, and applications. Many guest OSes can run on the top of the hypervisor. However, not all guest OSes are created equal.

The guest OS which has control ability, is called Domain 0 and the others are called Doman U. 

Domain 0 is privileged guest OS of xen. It is first loaded when xen boots without any file systems drivers being available. Domain 0 is designed to access hardware directly and manages devices. One of responsibilities of Domain 0 is to allocate and map hardware resources for the guest domains.

Xen is a based on linux with C2 level security. If Domain 0 is compromised the hacker can control the entire system, So, in the VM system security policies are needed to improve the security of Domain 0.

Domain 0, behaving as a VMM, allows users to create, copy, save, read, modify, share, migrate and roll back as easily as manipulating a file.


### KVM(Kernel-based Virtual Machine)

Kernel-based Virtual Machine(KVM) is an open source virtualization technology built into Linux. Specifically, KVM lets you turn Linux into a hypervisor that allows a host machine to run multiple, isolated virtual environment called guest or virtual machines.

KVM converts Linux into a type-1 hypervisor. All hypervisor need some operating system-level components such as a memory manager, procees schedular, I/O stack, device drivers, security manager, a network stack. KVM has all these components because it's part of the Linux kernel.