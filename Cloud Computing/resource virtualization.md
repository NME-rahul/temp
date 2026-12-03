## Memory virtualization

In traditional exeution environment, the operating system maintains mapping of virtual memory to machine memory  using page tables, which is a one stage mapping from virtual memory to machine memory. All modern x86 CPUs include a memory management unit(MMU) and a Translation Lookaside Buffer(TLb) to opimize virtual memory performence. In a virtual execution environment, virtual memory virtualization involves sharing physical system memory in RAM and dynamically allocating it to the physical memory of the VMs.


## I/O Virtualization

I/O virtualization involves managing the routing of I/O reequest between virtual and the shared physical hardware. At the time of this writing, there are three ways to implement I/O virtualization:

* Full device eumulation
* para-virtualization
* direct I/O


## CPU virtualization