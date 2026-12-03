### MapReduce

MapReduce is a model, used for efficient processing in parallel over large data-sets in a distributed manner. The data is first split and then combined to produce the final result.

The purpose of MapReduce in Hadoop is to Map each of the jobs and Reduce it to equvivalent tasks for providing less overhead over the cluster network and to reduce the processing power. The MapReduce task is mainly divided into two phases Map phase and Reduce phase.


![](https://media.geeksforgeeks.org/wp-content/cdn-uploads/20200908123810/MapReduce-Architecture.jpg)


**Components of MapReduce Architecture**
1. Client: The MapReduce client is the one who brings the job for MapReduce. The clients can be multiple.
2. Job: The job is the actual work that client wanted to do, which is included of so many smaller tasks.
3. Hadoop MapReduce Master: it divides the particular job into subsequent job-parts.
4. Job-parts: Task  or sub-jobs that are obtained after dividin the main job.
5. Input Data: The data that is fed to the MapReduce for processing.
6. Output Data: The final result is obtained after the processing.