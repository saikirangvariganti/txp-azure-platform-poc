# Azure Platform Engineering POC — TXP Technology

Enterprise-scale Azure Landing Zone with Terraform/Bicep IaC, AKS container platform, AI/ML workload infrastructure, Azure DevOps CI/CD, and governance controls.

## Architecture

```
Management Group
├── Platform Subscription
│   ├── Hub VNet (Firewall, VPN Gateway, Bastion)
│   ├── Azure Policy Assignments
│   └── Log Analytics Workspace
├── Workload Subscription (Spoke)
│   ├── Spoke VNet (peered to Hub)
│   ├── AKS Cluster (Azure CNI, Workload Identity)
│   ├── Azure SQL Database
│   ├── Storage Account
│   └── Key Vault
└── AI/ML Subscription (Spoke)
    ├── Azure Machine Learning Workspace
    ├── GPU Compute Cluster
    └── Container Registry
```

## Project Structure

```
POC_Project/
├── terraform/              # Terraform modules for Landing Zone
│   ├── modules/
│   │   ├── hub-vnet/       # Hub VNet with Firewall, Bastion
│   │   ├── spoke-vnet/     # Spoke VNet with peering
│   │   ├── aks/            # AKS cluster with workload identity
│   │   ├── nsg/            # Network Security Groups
│   │   └── azure-policy/   # Azure Policy assignments
│   └── environments/
│       ├── dev/            # Dev environment config
│       └── prod/           # Prod environment config
├── bicep/                  # Bicep templates for AI/ML infra
│   ├── modules/            # ML workspace, GPU compute
│   └── parameters/         # Environment parameters
├── pipelines/              # Azure DevOps YAML pipelines
├── kubernetes/             # AKS deployment configs
│   ├── helm/               # Helm charts
│   └── manifests/          # Raw K8s manifests
├── governance/             # Azure Policy & RBAC configs
│   ├── policies/           # Custom policy definitions
│   └── rbac/               # Role assignments
├── scripts/                # Utility scripts
└── tests/                  # 30+ automated tests
    ├── terraform/
    ├── bicep/
    ├── kubernetes/
    ├── governance/
    ├── pipelines/
    └── integration/
```

## Key Features

- **Azure Landing Zone**: Hub-spoke network topology with Azure Firewall, Bastion, and VPN Gateway
- **AKS Platform**: Managed Kubernetes with Azure CNI, workload identity, autoscaling, and Helm deployments
- **AI/ML Infrastructure**: Bicep templates for Azure ML workspace, GPU compute clusters, and MLOps pipelines
- **CI/CD**: Azure DevOps multi-stage YAML pipelines with Terraform plan/apply gates
- **Governance**: Azure Policy for compliance, Entra ID RBAC with PIM, Key Vault integration

## Prerequisites

- Azure subscription with Owner/Contributor access
- Terraform >= 1.5
- Azure CLI >= 2.50
- kubectl >= 1.27
- Helm >= 3.12
- Bicep CLI >= 0.20

## Quick Start

```bash
# 1. Initialize Terraform
cd terraform/environments/dev
terraform init

# 2. Plan and apply Landing Zone
terraform plan -out=tfplan
terraform apply tfplan

# 3. Deploy AI/ML infrastructure
az deployment group create \
  --resource-group rg-aiml-dev \
  --template-file bicep/modules/ml-workspace.bicep \
  --parameters bicep/parameters/dev.json

# 4. Configure AKS access
az aks get-credentials --resource-group rg-aks-dev --name aks-txp-dev

# 5. Deploy workloads via Helm
helm install azure-ml-app kubernetes/helm/azure-ml-app
```

## Testing

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test suite
python -m pytest tests/terraform/ -v
python -m pytest tests/governance/ -v
```

## Technologies

| Category | Tools |
|----------|-------|
| IaC | Terraform, Bicep |
| Container Platform | AKS, Docker, Helm |
| CI/CD | Azure DevOps YAML Pipelines |
| Networking | Hub-Spoke VNet, Azure Firewall, NSG |
| Identity | Entra ID, Workload Identity, PIM |
| AI/ML | Azure ML Workspace, GPU Compute, MLOps |
| Governance | Azure Policy, RBAC, Key Vault |
| Monitoring | Azure Monitor, Prometheus, Grafana |

## Author

Sai Kiran Goud Variganti — [GitHub](https://github.com/saikirangvariganti)
