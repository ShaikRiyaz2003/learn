# AWS 
- plural sight

## AWS Responsibility Model
![alt text](image.png)

### Example
- ![alt text](image-1.png)
- ![alt text](image-2.png)
- ![alt text](image-3.png)

![alt text](image-4.png)
- IaaS (EC2) vs PaaS (DB) vs SaaS (Lambda)

- Benefits of AWS Shared Responsibility
    - Reduce burden (burden: IaaS > PaaS > SaaS)
    - Scalability (increases compute on high demand)
    - Reliability (no need to worry about server failure)
    - Seamless integration

## [Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/)

- ![alt text](image-5.png)

- Basically, this is for disaster recovery.
- Edge locations are part of Content Delivery Network(CDN) (cloudFront, Global accelarator)
![alt text](image-6.png)
- global accelarator uses the best route in the traffic to reach the nearest path b/w user to aws service
![alt text](image-7.png)
![alt text](image-8.png)
- major difference between the cloudFront and global accelarator is global accelarator uses the aws backbone to prioritize the request and decreases the latency
![alt text](image-9.png)
![alt text](image-10.png)
![alt text](image-11.png)



## Extras

### Key topics to focus on for cloud practitioner
- AWS Well-Architecture Framework
- AWS Shared Responsibility Model
- How do regions and zones keep your service running?
- How do AWS edge locations deliver faster service?
