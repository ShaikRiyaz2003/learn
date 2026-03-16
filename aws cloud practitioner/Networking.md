# AWS Networking

## IP Addressing and CIDR
- CIDR = Class less inter domain routing (198.168.0.0/24)
    - 198.168.0.0 - network ip
    - 198.168.0.255 - broadcast 
    - no of ips from a cidr = 2^(32-n) and you can connect 2^(32-n) - 2 hosts

    - But in AWS 5 ips are reserved
        - Network (0)
        - DNS (1)
        - route (2)
        - future (3)
        - broadcast (255)
    - total no of ips can be created in aws = 2^(32-n) and no of hosts can be connected = 2^(32-n) - 5
- CIDR's that are allowed for VPC are /16 to /28
- basically when you are creating a VPC you specify the size of vpc in CIDR
    ![VPC](image-8.png)


- In the above example, there is no distinction between public and private subnets. This is where the Internet Gateway and Route Table come into play.

![Gateway + VPC](image-9.png)
