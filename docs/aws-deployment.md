
# AWS Deployment Approach

## 1. Overview

This document describes the proposed deployment of the
containerized Flask application on Amazon Web Services.

The application has been implemented and tested locally using
Docker, GitHub Actions and Kubernetes (Kind).

Actual AWS deployment has not been performed, as the assignment
only requires a documented implementation approach.

## 2. Selected AWS Runtime

Amazon EC2 with Docker has been selected because:

- It is simple to configure and manage for a small application.
- It supports the existing Docker image.
- It provides control over the operating system and networking.
- It does not require a managed orchestration platform.
- It is suitable for demonstrating basic AWS concepts.

## 3. AWS Architecture Diagram

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Run Tests]
    D --> E[Build Docker Image]
    E --> F[Amazon ECR]

    IAM1[IAM Role - GitHub OIDC] -.-> C

    subgraph AWS[AWS Cloud]
        F
        subgraph VPC[Amazon VPC]
            subgraph SUBNET[Public Subnet]
                SG[Security Group]
                EC2[Amazon EC2]
                APP[Dockerized Flask Application]
                SG --> EC2
                EC2 --> APP
            end
        end

        IAM2[EC2 IAM Role] -.-> EC2
        F -->|Pull Image| EC2
        APP --> CW[Amazon CloudWatch]
        IGW[Internet Gateway] --> SG
    end

    USER[End User] --> IGW
```

## 4. AWS Services

| Service | Purpose |
|---|---|
| Amazon ECR | Stores Docker container images |
| Amazon EC2 | Runs the Dockerized application |
| IAM | Manages permissions and AWS authentication |
| Amazon VPC | Provides an isolated network |
| Public Subnet | Hosts the EC2 instance |
| Internet Gateway | Enables internet connectivity |
| Security Group | Controls inbound and outbound traffic |
| CloudWatch | Provides logging and monitoring |

## 5. Proposed Deployment Process

1. The developer pushes source code to GitHub.
2. GitHub Actions automatically starts the CI pipeline.
3. Python dependencies are installed.
4. Automated tests are executed.
5. The Docker image is built if all tests pass.
6. GitHub Actions authenticates with AWS using an IAM role
   and OpenID Connect (OIDC).
7. The Docker image is tagged and pushed to Amazon ECR.
8. An EC2 instance authenticates with ECR using its IAM role.
9. The image is pulled from ECR onto the EC2 instance.
10. Docker starts the application container.
11. Users access the application through the EC2 public IP.

The existing CI workflow performs steps 1 through 5.
The AWS integration is a proposed extension.

## 6. Amazon ECR Configuration

Create a private ECR repository named devops-app in the
Mumbai region (ap-south-1).

Example AWS CLI command:

```bash
aws ecr create-repository \
  --repository-name devops-app \
  --region ap-south-1
```

After configuring GitHub Actions with an AWS IAM role,
the following commands can be executed by the workflow.

The AWS account ID below is an example and must be replaced.

```bash
AWS_REGION=ap-south-1
AWS_ACCOUNT_ID=123456789012
ECR_REGISTRY=$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
IMAGE_TAG=$GITHUB_SHA

aws ecr get-login-password --region $AWS_REGION \
  | docker login --username AWS --password-stdin $ECR_REGISTRY

docker tag devops-app:1.0 \
  $ECR_REGISTRY/devops-app:$IMAGE_TAG

docker push $ECR_REGISTRY/devops-app:$IMAGE_TAG
```

Using the Git commit SHA as an image tag helps identify
which source code version produced each image.

The push operation would run only for successful builds
on the trusted main branch, not untrusted pull requests.

## 7. IAM Configuration

Two separate IAM roles would be configured.

### GitHub Actions IAM Role

- Authenticate through GitHub OIDC.
- Obtain temporary AWS credentials.
- Push images to the specified ECR repository.
- Restrict the trust policy to the repository and main branch.
- Follow the principle of least privilege.

### EC2 IAM Role

- Authenticate with Amazon ECR.
- Pull container images.
- Publish application logs to CloudWatch when configured.

The EC2 IAM role would be attached using an instance profile.

No permanent AWS access keys would be stored in the
repository or on the EC2 instance.

## 8. EC2 Deployment

Launch an Amazon Linux 2023 EC2 instance in a public subnet.

Prerequisites:

- Docker installed and running.
- AWS CLI available.
- IAM instance role attached.
- Network connectivity to Amazon ECR.
- Appropriate Security Group rules.

Example Docker installation commands:

```bash
sudo dnf install -y docker
sudo systemctl enable --now docker
```

Authenticate to ECR and pull the application image.

Replace the example account ID and image tag with actual
values from the successful GitHub Actions build.

```bash
AWS_REGION=ap-south-1
AWS_ACCOUNT_ID=123456789012
ECR_REGISTRY=$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
IMAGE_TAG=REPLACE_WITH_GIT_COMMIT_SHA

aws ecr get-login-password --region $AWS_REGION \
  | sudo docker login --username AWS \
    --password-stdin $ECR_REGISTRY

sudo docker pull $ECR_REGISTRY/devops-app:$IMAGE_TAG
```

Start the application:

```bash
sudo docker run -d \
  --name devops-app \
  --restart unless-stopped \
  -p 8080:8080 \
  -e APP_MESSAGE="Hello from AWS EC2" \
  $ECR_REGISTRY/devops-app:$IMAGE_TAG
```

Verify the container:

```bash
sudo docker ps
sudo docker logs devops-app
curl http://localhost:8080/health
```

For subsequent deployments, the existing container would
be stopped and replaced with the new image.

## 9. VPC and Networking

The EC2 instance would be hosted in a public subnet
inside an Amazon VPC.

The subnet route table would contain a default route
to an Internet Gateway.

The EC2 instance would have a public IPv4 address for
external application access and a private IP address
for communication within the VPC.

Docker would map the EC2 host port 8080 to port 8080
inside the application container.

## 10. Security Group Configuration

Suggested inbound rules for the demonstration:

| Protocol | Port | Source | Purpose |
|---|---|---|---|
| TCP | 22 | Administrator IP /32 | SSH administration |
| TCP | 8080 | Reviewer IP /32 | Application access |

Outbound connectivity would allow the instance to access
Amazon ECR, CloudWatch and required software repositories.

Security considerations:

- Restrict SSH access to trusted IP addresses.
- Use IAM roles instead of permanent credentials.
- Run the application container as a non-root user.
- Do not commit passwords, tokens or private keys.
- Regularly update the operating system and container image.
- Use HTTPS for production deployments.

## 11. Application Access

For the demonstration, the application would be accessible at:

http://EC2_PUBLIC_IP:8080/

Health endpoint:

http://EC2_PUBLIC_IP:8080/health

Access would be permitted only for approved source addresses
according to the Security Group rules.

For a production environment, an Application Load Balancer,
HTTPS using AWS Certificate Manager and private application
subnets would be preferred.

## 12. CloudWatch Logging and Monitoring

Amazon CloudWatch would be used to monitor:

- EC2 CPU utilization.
- EC2 instance status checks.
- Network traffic.
- Application logs.
- Memory and disk utilization using the CloudWatch Agent.

Application logs could be sent to CloudWatch Logs using
the Docker awslogs logging driver.

This would require a configured CloudWatch log group,
appropriate IAM permissions and logging options when
starting the Docker container.

CloudWatch alarms could notify administrators when
resource utilization exceeds configured thresholds.

## 13. Limitations and Future Improvements

This architecture is intended for a basic demonstration.

A production deployment could additionally use:

- Gunicorn or another production WSGI server.
- Application Load Balancer and HTTPS.
- Auto Scaling Groups.
- Private subnets.
- Automated deployment using AWS Systems Manager.
- Amazon ECS or Amazon EKS.
- Image vulnerability scanning.

## 14. Conclusion

The proposed architecture demonstrates how the existing
Flask application can move from a local development
environment to AWS using GitHub Actions, Docker,
Amazon ECR and Amazon EC2.

The AWS implementation is documented but has not been
executed as part of this assignment.


