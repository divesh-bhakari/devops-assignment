
# Linux and Networking Documentation

## 1. Overview

This document explains the Linux commands and networking
concepts required to operate, monitor and troubleshoot
the containerized Flask application.

## 2. CPU Monitoring

| Command | Purpose |
|---|---|
| top | Displays real-time CPU and process utilization |
| uptime | Shows system uptime and load averages |
| lscpu | Displays CPU architecture and processor details |
| nproc | Displays available processing units |

Example:

```bash
top
uptime
lscpu
```

These commands help identify CPU bottlenecks and processes
consuming excessive system resources.

## 3. Memory Monitoring

| Command | Purpose |
|---|---|
| free -h | Displays total, used and available memory |
| vmstat 1 | Displays memory, CPU and system activity |
| cat /proc/meminfo | Displays detailed memory information |

Example:

```bash
free -h
vmstat 1
```

Memory monitoring helps identify excessive application
memory consumption and potential resource shortages.

## 4. Disk Monitoring

| Command | Purpose |
|---|---|
| df -h | Displays filesystem disk usage |
| du -sh * | Displays the size of files and directories |
| lsblk | Lists storage devices and partitions |
| docker system df | Displays Docker storage usage |

Example:

```bash
df -h
du -sh *
docker system df
```

Disk monitoring is important because Docker images,
application logs and containers consume storage space.

## 5. Running Processes

| Command | Purpose |
|---|---|
| ps aux | Lists running processes |
| top | Monitors processes in real time |
| pgrep -af python | Finds Python processes |
| kill PID | Requests termination of a process |
| docker ps | Lists running Docker containers |

Example:

```bash
ps aux
pgrep -af python
docker ps
```

These commands help verify whether the application
and supporting services are running.

## 6. Listening Ports

The following commands identify listening network ports:

```bash
ss -tulnp
sudo lsof -i :8080
```

The application listens on TCP port 8080.

If the application is inaccessible, these commands help
verify whether a process is listening on the expected port.

## 7. Network Interfaces and Routes

| Command | Purpose |
|---|---|
| ip addr | Displays network interfaces and IP addresses |
| ip link | Displays network interface information |
| ip route | Displays the routing table |
| ping | Tests basic network reachability using ICMP |
| curl | Tests HTTP application connectivity |

Example:

```bash
ip addr
ip route
curl http://localhost:8080/health
```

Network interfaces provide connectivity, while routing
tables determine how network traffic reaches its destination.

## 8. Application Logs

Docker application logs:

```bash
docker logs devops-container
docker logs -f devops-container
```

Kubernetes application logs:

```bash
kubectl logs -l app=devops-app --tail=20
```

Kubernetes troubleshooting:

```bash
kubectl get pods
kubectl describe pods -l app=devops-app
kubectl get events
```

Linux service logs:

```bash
journalctl -u docker
```

Logs help identify application errors, startup failures,
HTTP requests and container-related problems.

## 9. 127.0.0.1 vs 0.0.0.0

### 127.0.0.1

127.0.0.1 is the loopback address, commonly known as localhost.

An application bound to this address accepts connections
through the local loopback interface only.

### 0.0.0.0

When used as a listening address, 0.0.0.0 allows an
application to listen on all available IPv4 interfaces.

The Flask application is configured to listen on
0.0.0.0:8080 so that it can receive traffic originating
outside its container.

Actual accessibility depends on port mapping, routing
and firewall configuration.

## 10. Public IP vs Private IP

### Public IP

A public IP address is globally routable and can be used
for internet communication when network access is permitted.

An EC2 public IP can provide external application access.

### Private IP

A private IP address is used for internal communication
and is not directly routable on the public internet.

Examples:

- 10.0.0.10
- 192.168.1.10
- 172.17.0.3

Docker assigns private IP addresses to containers.
Kubernetes also assigns internal IP addresses to pods.

## 11. Host Port vs Container Port

Docker command:

```bash
docker run -d -p 8080:8080 devops-app:1.0
```

The first port is the host port.
The second port is the container port.

Traffic flow:

Browser -> Host port 8080 -> Container port 8080 -> Flask

The host port can be different from the container port.

For example:

```bash
docker run -d -p 9090:8080 devops-app:1.0
```

The application would be accessible through host port 9090,
while Flask continues listening on container port 8080.

## 12. TCP and HTTP

### TCP

Transmission Control Protocol is a transport-layer protocol
that provides reliable, ordered delivery of data between
network endpoints.

A TCP connection is established using a three-way handshake:

1. SYN
2. SYN-ACK
3. ACK

### HTTP

Hypertext Transfer Protocol is an application-layer
protocol used for communication between clients and servers.

The Flask application provides two HTTP GET endpoints:

- GET /          - Returns a welcome message.
- GET /health    - Returns application health status.

Common HTTP status codes:

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 400 | Bad request |
| 404 | Resource not found |
| 500 | Internal server error |
| 503 | Service unavailable |

The application uses HTTP over TCP port 8080.

## 13. AWS Security Groups

An AWS Security Group is a stateful virtual firewall
that controls inbound and outbound traffic associated
with AWS resources such as EC2 instances.

Security Groups allow traffic based on protocol,
port numbers and source or destination.

Example inbound configuration:

| Protocol | Port | Source | Purpose |
|---|---|---|---|
| TCP | 22 | Administrator IP | SSH |
| TCP | 8080 | Approved client IP | Application access |

Security Groups are stateful, meaning response traffic
for an allowed connection is automatically permitted.

Only required ports should be opened, and administrative
access should be restricted to trusted IP addresses.

## 14. Application Troubleshooting Approach

If the application is not accessible:

1. Check CPU, memory and disk utilization.
2. Verify that the application or container is running.
3. Confirm that the application is listening on port 8080.
4. Check Docker port mapping or Kubernetes Service settings.
5. Verify network interfaces and routes.
6. Test the health endpoint using curl.
7. Inspect application and container logs.
8. Check Kubernetes pod status and health probes.
9. Verify firewall and AWS Security Group configuration
   when operating the application on AWS.

## 15. Conclusion

Linux monitoring and networking commands are essential
for maintaining application availability, identifying
resource bottlenecks and troubleshooting connectivity.

These commands and concepts can be applied to local
Docker containers, Kubernetes workloads and AWS EC2
deployments.
