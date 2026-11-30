# Week 10: CI/CD Pipeline with GitHub Actions

## Overview

This project implements a CI/CD pipeline that automatically builds and deploys the PropertyLite Flask API to Amazon ECS using GitHub Actions.

## Architecture

- **GitHub:** Source code repository.
- **GitHub Actions:** Automates the build and deployment process.
- **AWS IAM OIDC:** Allows GitHub Actions to assume an AWS IAM role without storing long-term AWS access keys.
- **Amazon ECR:** Stores the Docker image.
- **Amazon ECS Fargate:** Runs the PropertyLite API container.

## Deployment Workflow

When code is pushed to the `main` branch:

1. GitHub Actions checks out the repository.
2. GitHub authenticates with AWS through OIDC.
3. Docker builds the PropertyLite image.
4. The image is pushed to Amazon ECR.
5. ECS is instructed to start a new deployment.

The ECS service uses the rolling deployment strategy.

## Security

The IAM role trust policy restricts access to this repository's `main` branch. GitHub Actions uses temporary credentials through OIDC instead of permanent AWS access keys.

## Deployment Verification

The `/health` endpoint was updated to return:

```json
{
  "status": "ok",
  "version": "1.1"
}
```

The live ECS API can be tested at:

`http://<ECS-PUBLIC-IP>:8080/health`

## AWS Resources

- ECR repository: `property-api`
- ECS cluster: `training-cluster`
- ECS service: `property-api-service`
- IAM deployment role: `github-actions-deploy-role`
- IAM execution role: `ecs-task-execution-role`

## Blue/Green Deployment Concept

Blue/green deployment uses two environments. The current production environment (blue) continues serving traffic while a new environment (green) is prepared and tested. Traffic is switched to green after validation.

This lab's ECS service uses rolling deployments rather than a configured blue/green deployment.
## Deployment Verification

The GitHub Actions workflow completed successfully.

- Workflow: `Deploy PropertyLite to ECS`
- Run ID: `46476362218`
- Branch: `main`
- Result: Successful

The deployed API's `/health` endpoint was reachable during testing and returned:

```json
{
  "status": "ok"
}
