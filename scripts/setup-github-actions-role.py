#!/usr/bin/env python3
"""
Setup AWS IAM role for GitHub Actions OIDC
Run this once to configure GitHub Actions to push to ECR
"""

import json
import boto3
import subprocess

def setup_github_oidc():
    iam = boto3.client('iam', region_name='ap-southeast-1')
    
    # GitHub OIDC provider
    provider_arn = 'arn:aws:iam::1562990695530:oidc-provider/token.actions.githubusercontent.com'
    
    trust_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {
                    "Federated": "arn:aws:iam::1562990695530:oidc-provider/token.actions.githubusercontent.com"
                },
                "Action": "sts:AssumeRoleWithWebIdentity",
                "Condition": {
                    "StringEquals": {
                        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"
                    },
                    "StringLike": {
                        "token.actions.githubusercontent.com:sub": "repo:RealHuslen/yellbook:*"
                    }
                }
            }
        ]
    }
    
    # ECR push policy
    ecr_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "ecr:GetDownloadUrlForLayer",
                    "ecr:BatchGetImage",
                    "ecr:PutImage",
                    "ecr:InitiateLayerUpload",
                    "ecr:UploadLayerPart",
                    "ecr:CompleteLayerUpload",
                    "ecr:GetAuthorizationToken"
                ],
                "Resource": [
                    "arn:aws:ecr:ap-southeast-1:1562990695530:repository/yellbook-api",
                    "arn:aws:ecr:ap-southeast-1:1562990695530:repository/yellbook-web"
                ]
            }
        ]
    }
    
    try:
        # Create role
        role_response = iam.create_role(
            RoleName='github-actions-role',
            AssumeRolePolicyDocument=json.dumps(trust_policy),
            Description='Role for GitHub Actions to push to ECR'
        )
        print(f"✅ Role created: {role_response['Role']['Arn']}")
        
        # Attach inline policy
        iam.put_role_policy(
            RoleName='github-actions-role',
            PolicyName='ecr-push-policy',
            PolicyDocument=json.dumps(ecr_policy)
        )
        print("✅ ECR push policy attached")
        
        return role_response['Role']['Arn']
    except iam.exceptions.EntityAlreadyExistsException:
        print("⚠️  Role already exists")
        return "arn:aws:iam::1562990695530:role/github-actions-role"

if __name__ == '__main__':
    setup_github_oidc()
