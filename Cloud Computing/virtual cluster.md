### Virtual Clusters and resource management

Virtual cluster are built by the installing VM in physical cluster of servers. a physical cluster is a collection of servers interconnected by a physical network such as a LAN. VMs in a virtual cluster are interconnected logically by a virtual network across physical networks.

**Properties of virtual clusters**

* The virtual cluster node can be either physical or virtual machines. Multiple Vms running with different OSes can be deployed on the same physical node.
* A VM runs with a guest OS. which is often different from the host OS, that manages the resources in the physical machine, where the VM is implemented
* The purpose of using VMs is to consolidate multiple functionalities on the same server. This will greatly enhance server utilization and application flexibility.
* VMs can be colonized(replicated) in multiple servers for the purpose of promoting paralleism, fault tolerance, and disaster recovery.
* The size of a virtual cluster can grow or shrink dynamically, similar to the way an overlay network varies in size in peer-to-peer network.
* The failure of any physical nodes may disable some VMs installed on the failing nodes. But the failure of VMS will not pull down the host system.


