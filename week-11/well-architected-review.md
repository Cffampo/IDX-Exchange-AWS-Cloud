# Week 11: AWS Well-Architected Review

## Project: IDX Exchange / PropertyLite

This review evaluates the current capstone-in-progress against the six pillars of the AWS Well-Architected Framework.

The project uses a containerized Flask API deployed through Amazon ECS Fargate and Amazon ECR. The deployment workflow uses GitHub Actions with AWS IAM OIDC authentication. Earlier project labs also explored services including RDS, DynamoDB, Lambda, API Gateway, and VPC networking.

## 1. Operational Excellence

**Current approach:** The project uses GitHub Actions to automate building and deploying the PropertyLite API to ECS. CloudWatch dashboards and alarms were also explored during Week 11.

**Gap:** Application logging and monitoring are not yet fully integrated into the deployment workflow. There is no established process for reviewing application errors or responding to operational alerts.

**Fix:** Configure CloudWatch log groups for ECS tasks, create useful metric alarms, and establish a routine for reviewing deployment failures and application logs.

## 2. Security

**Current approach:** The project uses IAM roles, GitHub Actions OIDC authentication, and least-privilege access practices. Networking has been explored using public and private subnets and security groups.

**Gap:** The temporary PropertyLite security group allowed inbound traffic on port 8080 from all IPv4 addresses. This is broader access than a production API should require.

**Fix:** Restrict inbound access to the API through an Application Load Balancer and appropriate security group rules. Keep application resources private wherever possible.

## 3. Reliability

**Current approach:** ECS Fargate provides managed container orchestration, and the project has explored load balancing and auto scaling.

**Gap:** The current deployment used only one running ECS task. A single task creates a potential single point of failure if it becomes unhealthy.

**Fix:** Configure ECS service health checks and desired capacity across multiple Availability Zones. Add ECS service auto scaling to maintain availability as demand changes.

## 4. Performance Efficiency

**Current approach:** The project uses containerized services and has explored managed database options such as Amazon RDS and DynamoDB.

**Gap:** There is not yet enough performance testing or monitoring data to determine whether the API's CPU, memory, and database resources are appropriately sized under realistic workloads.

**Fix:** Use CloudWatch metrics and controlled load testing to identify bottlenecks. Adjust Fargate CPU and memory allocations based on measured resource utilization.

## 5. Cost Optimization

**Current approach:** The project uses small Fargate task allocations and has practiced deleting temporary AWS infrastructure after completing labs. A total AWS cost alarm has also been configured.

**Gap:** There is no established recurring process for reviewing service-level spending or identifying idle resources. Resources such as NAT Gateways and continuously running compute can create unnecessary costs.

**Fix:** Review AWS Cost Explorer regularly, use AWS Budgets and billing alerts, and remove temporary resources after experiments. Right-size compute and database resources based on actual usage.

## 6. Sustainability

**Current approach:** The project uses managed AWS services and small Fargate task allocations rather than maintaining dedicated servers.

**Gap:** Resource utilization has not been measured over time, so there is no evidence that compute and database capacity consistently matches actual demand.

**Fix:** Monitor resource utilization, use auto scaling where appropriate, and select the smallest practical resource allocations that meet performance and availability requirements.

## Overall Assessment

The capstone has established a foundation for cloud deployment, infrastructure management, and automated delivery. The main areas for improvement are production-grade monitoring, tighter network access, multi-task reliability, performance measurement, and ongoing cost management.

The next priority is to strengthen observability and security while continuing to develop the application. Future architecture decisions should balance reliability and performance with cost and sustainability.
