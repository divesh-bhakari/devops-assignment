
# DevOps Engineer Technical Assignment

**Author:** Divesh Shivraj Bhakari

## 1. Project Overview

This project demonstrates the development, testing,
containerization and deployment of a simple Python Flask
web application using modern DevOps tools and practices.

The implementation covers:

- Python Flask application development
- Automated testing using Pytest
- Docker containerization
- Non-root container execution
- Continuous Integration using GitHub Actions
- Local Kubernetes deployment using Kind
- Configuration management using ConfigMap
- Readiness and liveness health probes
- AWS deployment architecture documentation
- Linux and networking documentation

The application has been implemented locally.
The AWS deployment is provided as a documented approach.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Flask | HTTP web application |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code repository |
| Docker | Containerization |
| GitHub Actions | Continuous Integration |
| Kind | Local Kubernetes cluster |
| Kubectl | Kubernetes management |
| Amazon EC2 | Proposed AWS runtime |
| Amazon ECR | Proposed container registry |
| Amazon CloudWatch | Proposed logging and monitoring |

## 3. Project Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Automated Tests]
    D --> E[CI Docker Build]

    A --> F[Local Docker Build]
    F --> G[Docker Container]
    F --> H[Kind Cluster]
    H --> I[Kubernetes Service]
    I --> J[Pod 1]
    I --> K[Pod 2]
    L[ConfigMap] --> J
    L --> K

    E -. Proposed AWS Integration .-> M[Amazon ECR]
    M -. Proposed Deployment .-> N[Amazon EC2]
```

## 4. Prerequisites

Ensure the following tools are installed:

- Python 3.12 or compatible Python 3 version
- Git
- Docker Desktop or Docker Engine
- Kind
- Kubectl
- GitHub account for CI workflow execution

Docker must be running before performing Docker or Kind
operations.

An AWS account is not required for local implementation.

## 5. Clone the Repository

```bash
git clone https://github.com/divesh-bhakari/devops-assignment.git
cd devops-assignment
```

## 6. Run the Application Locally

### Windows PowerShell

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Start the Application

```bash
python app/main.py
```

The application listens on port 8080.

Available endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Returns a welcome message |
| GET | /health | Returns application health status |

Application URLs:

- http://localhost:8080/
- http://localhost:8080/health

Example homepage response:

```json
{
  "message": "Welcome to my DevOps application"
}
```

Example health response:

```json
{
  "status": "healthy"
}
```

## 7. Environment Variable Configuration

The application uses the APP_MESSAGE environment variable
to configure the homepage response.

Windows PowerShell:

```powershell
$env:APP_MESSAGE = "Hello DevOps"
python app/main.py
```

Linux or macOS:

```bash
APP_MESSAGE="Hello DevOps" python app/main.py
```

This allows application configuration to change without
modifying the source code.

## 8. Automated Testing

Run the automated tests using:

```bash
python -m pytest -v
```

The test suite covers:

- Homepage endpoint
- Health endpoint
- Environment variable configuration

Expected result:

```text
3 passed
```

## 9. Docker Implementation

The application includes:

- Lightweight Python base image
- Dockerfile
- .dockerignore
- Environment variable configuration
- Application port configuration
- Non-root application user

### Build the Docker Image

```bash
docker build -t devops-app:1.0 .
```

### Verify the Image

```bash
docker images
```

### Run the Docker Container

Stop the locally running Flask application first if
port 8080 is already occupied.

```bash
docker run -d --name devops-container -p 8080:8080 devops-app:1.0
```

### Run with Custom Configuration

Use this command instead of the previous run command,
or remove the previous container before executing it.

```bash
docker run -d --name devops-container -p 8080:8080 -e APP_MESSAGE="Hello from Docker" devops-app:1.0
```

### Verify the Container

```bash
docker ps
docker logs devops-container
docker exec devops-container whoami
```

The application runs as the non-root user appuser.

Access the application:

- http://localhost:8080/
- http://localhost:8080/health

### Stop and Remove the Container

```bash
docker stop devops-container
docker rm devops-container
```

## 10. GitHub Actions CI Pipeline

The workflow is defined in:

.github/workflows/ci.yml

The pipeline is triggered automatically on:

- Pushes to the main branch
- Pull requests targeting the main branch

The workflow performs the following steps:

1. Starts an Ubuntu-based GitHub-hosted runner.
2. Checks out the source code.
3. Configures Python 3.12.
4. Installs application dependencies.
5. Executes automated tests using Pytest.
6. Builds the Docker image.

If the automated tests or Docker image build fail,
the workflow is marked as failed.

The workflow status and execution logs can be viewed
under the Actions tab of the GitHub repository.

The current implementation performs Continuous
Integration. AWS image publishing and deployment
are documented as proposed extensions.

## 11. Kubernetes Deployment Using Kind

The application is deployed using a local Kubernetes cluster.

### Create the Kubernetes Cluster

Ensure Docker is running.

```bash
kind create cluster --name devops-cluster
```

### Verify the Cluster

```bash
kubectl cluster-info --context kind-devops-cluster
kubectl get nodes
```

### Build and Load the Docker Image

If the image has not already been built:

```bash
docker build -t devops-app:1.0 .
```

Load the image into the Kind cluster:

```bash
kind load docker-image devops-app:1.0 --name devops-cluster
```

### Apply Kubernetes Manifests

Confirm the correct cluster context:

```bash
kubectl config use-context kind-devops-cluster
```

Apply the configuration files:

```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Wait until the deployment is ready:

```bash
kubectl rollout status deployment/devops-deployment
```

### Verify Kubernetes Resources

```bash
kubectl get deployments
kubectl get pods
kubectl get services
kubectl get configmaps
kubectl get all
```

The Deployment maintains two application replicas.

### Kubernetes Configuration

| Resource | Purpose |
|---|---|
| Deployment | Maintains two application replicas |
| Service | Provides stable internal network access |
| ConfigMap | Supplies the APP_MESSAGE variable |
| Readiness Probe | Checks if a pod can receive traffic |
| Liveness Probe | Checks if a container needs restarting |

Both health probes use the /health endpoint.

### Access the Application

```bash
kubectl port-forward service/devops-service 8081:8080
```

Keep the port-forwarding command running.

Application URLs:

- http://localhost:8081/
- http://localhost:8081/health

Port 8081 is used on the host to avoid conflicts with
the standalone Docker container running on port 8080.

Expected homepage response:

```json
{
  "message": "Hello from Kubernetes - Divesh"
}
```

### View Application Logs

```bash
kubectl logs -l app=devops-app --tail=20
```

### Inspect Health Probes

```bash
kubectl describe pods -l app=devops-app
```

### Demonstrate Self-Healing

List the pods:

```bash
kubectl get pods
```

Replace POD_NAME with an actual application pod name:

```bash
kubectl delete pod POD_NAME
kubectl get pods -w
```

Kubernetes automatically creates a replacement pod
to maintain the desired replica count of two.

This demonstrates pod-level recovery within a
single-node local Kubernetes cluster.

### Cleanup

Stop port forwarding using Ctrl+C.

The following command deletes the local Kind cluster
and its Kubernetes resources:

```bash
kind delete cluster --name devops-cluster
```

Run this command only when the demonstration is complete.

## 12. AWS Deployment Approach

The selected AWS runtime is Amazon EC2 with Docker.

Proposed deployment flow:

GitHub -> GitHub Actions -> Docker Image -> Amazon ECR
-> Amazon EC2 -> Application

The proposed architecture includes:

- Amazon ECR
- Amazon EC2
- IAM roles and GitHub OIDC
- VPC and public subnet
- Internet Gateway
- Security Groups
- CloudWatch logging and monitoring

Detailed architecture and deployment instructions:

[Read AWS Deployment Documentation](docs/aws-deployment.md)

Actual AWS resources have not been created as part
of this assignment.

## 13. Linux and Networking Documentation

The documentation covers:

- CPU, memory and disk monitoring
- Running processes
- Listening ports
- Network interfaces and routes
- Application logs
- Loopback and listening addresses
- Public and private IP addresses
- Docker port mapping
- TCP and HTTP fundamentals
- AWS Security Groups
- Application troubleshooting

[Read Linux and Networking Documentation](docs/linux-networking.md)

## 14. Security Considerations

- The application runs as a non-root container user.
- Configuration is managed using environment variables.
- ConfigMap contains non-sensitive configuration only.
- No credentials or authentication tokens are committed.
- GitHub Actions uses read-only repository permissions.
- Sensitive and unnecessary files are excluded using
  .gitignore and .dockerignore.
- AWS deployment would use IAM roles and temporary credentials.

## 15. Limitations

The application uses Flask's development server for
local demonstration purposes.

A production deployment should use a production WSGI
server, HTTPS, restricted network access, monitoring
and appropriate resource management.

The local Kubernetes cluster uses a single node and
is not intended to provide production-grade high availability.

## 16. Conclusion

This project demonstrates a complete local DevOps workflow,
including application development, automated testing,
Docker containerization, Continuous Integration and
Kubernetes deployment.

It also documents a proposed AWS deployment architecture
and the Linux and networking concepts required for
operating and troubleshooting the application.
