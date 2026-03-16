# AWS Compute Services

- Run applications without managing physical infrasture/servers
- Choose different type of computing power
- AWS provide a way to scale up or down

## Compute Options
### Elastic compute cloud (EC2)
![alt text](image.png)
### Elastic container Service (ECS)
![alt text](image-1.png)
### Elastic kubernetes Service (EKS)
![alt text](image-2.png)
### Lambda
![alt text](image-3.png)

---
## EC2
## Instance Types
- General Purpose - balance
- Compute Optimized - high processing power - gaming
- Memory Optimized - that need a lot of memory - big data processing
- Storage Optimized - that needs fast large scale storage - databases 
- Accelarated Computing - uses GPUs - ML, 3d rendering

## Auto Scaling
![alt text](image-4.png)
![alt text](image-5.png)

## Example
- creating a apache web server on ec2
- create a ec2 instance and follow the following cmds
```
sudo yum update -y
sudo yum install httpd -y
sudo yum start httpd -y
sudo yum enable httpd -y
sudo yum status httpd -y
```