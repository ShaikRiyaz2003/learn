# AWS Cloud Essentials

cloud computing - using computing as utility, pay as you go

![intro](image.png)
![services](image-2.png)

## Service models

![Iaas](image-1.png)
![Paas](image-3.png)
![Saas](image-4.png)

## deployment models

![public and private cloud](image-5.png)

## Advantages

- Avoid Upfront expenses
  - Advantage of variable expense
- Avoid running datacenters (operation overhead)
  - Focus on applications and customers
- Avoid focus on guessing infrastructure need (in case of sales inc in traffic)
  - Rather scale out or scale in when needed
- wanting and having the resources may take weeks
  - minutes between wanting and having the resource
- Fast deployment of applications/infrastruce world wide
- Take advantage of AWS global infrasture

## [Global InfraStructure of AWS](https://aws.amazon.com/about-aws/global-infrastructure/)

- Factors behind selecting a region

  - complaince with data governance and legal requirements
  - Latency
  - Available services within a region
  - Cost

- Availability Zones
  ![Availablity Zones](image-6.png) - availablity zones are collection of data centers - each availability zone has atleast 100km between them - to keep high availability(to avoid natural calamity)

- Local Zones

  - AWS local zones are a type of infrastructure deployments that places compute, storage, databases, and other [selected aws services](https://aws.amazon.com/about-aws/global-infrastructure/localzones/features/?nc=sn&loc=2)` close to high population and industry centers`
  - mainly for latency sensitive applications
    - AR/VR, real-time applications, media & Entertinment

- Edge Location
  ![Edge Location](image-7.png)

  - A site the CloudFront(CDN) uses to cache copies of your content for faster delivery to users at any location
  - To deliver content to end users with low Latency, CloudFront
  - These are connected via AWS backbone network
    - approx 300gbps speed

- CloudFront 
    - Amazon CloudFront is a web service that gives businesses and web application developers an easy and cost-effective way to distribute content with low latency and high data transfer speeds. 
    - Like other AWS services, Amazon CloudFront is a self-service, pay-per-use offering, requiring no long-term commitments or minimum fees. With CloudFront, your files are delivered to end-users using a global network of edge locations.

- [Networking](./Networking.md)
<p align="right">
by parul kundra GFG
</p>
