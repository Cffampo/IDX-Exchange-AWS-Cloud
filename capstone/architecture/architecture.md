# PropertyLite AWS Capstone Architecture

**Project:** IDX Exchange / PropertyLite  
**Environment:** AWS, us-east-1  
**Infrastructure Management:** Terraform  
**Application:** Flask REST API  
**Deployment:** GitHub Actions with AWS IAM OIDC

## 1. Project Overview

The PropertyLite capstone consolidates the AWS services and engineering practices developed throughout the cloud engineering internship into a single infrastructure-as-code deployment.

The application is a containerized Flask REST API that provides access to real estate property listings. The final environment uses managed AWS services for networking, compute, data storage, deployment, security, and observability.

All infrastructure is defined in Terraform to support repeatable deployments and controlled cleanup.

## 2. Architecture Components

| Layer | AWS Service | Responsibility |
|---|---|---|
| Networking | Amazon VPC | Isolated cloud network |
| Subnets | Public and private subnets across two AZs | Separate internet-facing and application resources |
| Routing | Internet Gateway and NAT Gateway | Internet connectivity |
| Load balancing | Application Load Balancer | Public HTTP entry point and health checks |
| Compute | Amazon ECS with Fargate | Run the PropertyLite container |
| Container registry | Amazon ECR | Store application images |
| Data | Amazon DynamoDB | Store and retrieve property listings |
| Security | AWS IAM | Control service and deployment permissions |
| Deployment strategy | AWS CodeDeploy | Manage ECS blue/green deployments |
| Monitoring | Amazon CloudWatch | Centralized logs, metrics, dashboard, and alarms |
| CI/CD | GitHub Actions | Build and deploy application changes |

## 3. Network Architecture

The application uses a custom VPC with CIDR range `10.1.0.0/16` across two Availability Zones in `us-east-1`.

The network contains:
- Two public subnets for the Application Load Balancer.
- Two private subnets for ECS Fargate tasks.
- One Internet Gateway for public internet connectivity.
- One NAT Gateway for outbound connectivity from private resources.

The NAT Gateway is intentionally limited to one to reduce infrastructure costs. This introduces an Availability Zone dependency that will be documented in the disaster recovery analysis.

## 4. Application Architecture

PropertyLite runs as a Docker container on Amazon ECS Fargate.

The Application Load Balancer accepts incoming HTTP traffic and forwards requests to healthy ECS tasks on port `8080`.

The application exposes:
- `GET /health` — application health check.
- `GET /properties` — retrieve property listings, with optional city filtering.
- `GET /properties/<listing_id>` — retrieve an individual listing.

The application retrieves property records from the DynamoDB `Properties` table rather than relying on a local CSV file.

## 5. Security Architecture

The architecture follows least-privilege access principles.

- The ALB is publicly accessible over HTTP for the capstone demonstration.
- ECS tasks run in private subnets.
- The ECS security group accepts application traffic only from the ALB security group.
- ECS task roles grant the application only the DynamoDB permissions it requires.
- ECS execution roles handle image retrieval, log delivery, and secret retrieval.
- GitHub Actions authenticates through IAM OIDC rather than long-lived AWS access keys.
- Blue/green deployments use CodeDeploy to shift traffic between ECS task sets.

## 6. CI/CD Architecture

GitHub Actions builds the PropertyLite Docker image, pushes it to Amazon ECR, and updates the ECS service.

The deployment workflow uses AWS IAM OIDC authentication.

Application changes merged or pushed to the `main` branch trigger the deployment workflow. Terraform manages the underlying infrastructure and deployment permissions.

## 7. Observability

Amazon CloudWatch provides:
- Centralized ECS application logs.
- A dashboard for application and infrastructure metrics.
- Alarms for relevant service health and resource conditions.

Monitoring resources are configured through Terraform.

## 8. Reliability and Disaster Recovery

The ECS service is distributed across private subnets in two Availability Zones. Its desired task count and health checks support replacement of unhealthy tasks.

The disaster recovery exercise will evaluate ECS task recovery and document measured recovery time.

Because the design uses one NAT Gateway, it does not provide complete network independence from an Availability Zone failure. This limitation will be included in the final disaster recovery report.

## 9. Cost Management

The capstone uses small Fargate task allocations and a single NAT Gateway to limit infrastructure costs.

Resources that incur ongoing charges will be deployed only for the required demonstration and testing period. After evidence is collected, Terraform will be used to destroy the temporary environment.

## 10. Deployment and Cleanup

The final infrastructure is provisioned and managed through Terraform.

The deployment process is:
1. Initialize Terraform.
2. Review the execution plan.
3. Apply the approved infrastructure configuration.
4. Deploy the application through GitHub Actions.
5. Verify API endpoints, monitoring, and recovery behavior.
6. Capture screenshots and testing evidence.
7. Destroy temporary infrastructure after validation.

## 11. Capstone Objectives

The completed project demonstrates:
- Infrastructure as Code with Terraform.
- Containerized application deployment using ECS Fargate.
- Load balancing and private networking.
- DynamoDB integration.
- IAM least-privilege permissions and OIDC authentication.
- Blue/green deployments.
- Automated CI/CD.
- CloudWatch observability.
- Disaster recovery testing and cost-conscious infrastructure management.

