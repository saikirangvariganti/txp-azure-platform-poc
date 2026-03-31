###############################################################################
# Prod Environment — Azure Landing Zone Composition
###############################################################################

terraform {
  required_version = ">= 1.5"

  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 3.80"
    }
  }

  backend "azurerm" {
    resource_group_name  = "rg-tfstate"
    storage_account_name = "sttxpterraformprod"
    container_name       = "tfstate"
    key                  = "prod.terraform.tfstate"
  }
}

provider "azurerm" {
  features {}
}

locals {
  environment = "prod"
  tags = {
    environment = "prod"
    project     = "txp-landing-zone"
    managed_by  = "terraform"
  }
}

module "hub_vnet" {
  source              = "../../modules/hub-vnet"
  resource_group_name = "rg-hub-${local.environment}"
  vnet_name           = "vnet-hub-${local.environment}"
  location            = var.location
  address_space       = ["10.0.0.0/16"]
  firewall_sku_tier   = "Premium"
  log_retention_days  = 90
  tags                = local.tags
}

module "spoke_vnet" {
  source                  = "../../modules/spoke-vnet"
  resource_group_name     = "rg-spoke-${local.environment}"
  vnet_name               = "vnet-spoke-${local.environment}"
  location                = var.location
  address_space           = ["10.2.0.0/16"]
  workload_subnet_prefix  = "10.2.1.0/24"
  aks_subnet_prefix       = "10.2.4.0/22"
  hub_vnet_id             = module.hub_vnet.vnet_id
  hub_vnet_name           = module.hub_vnet.vnet_name
  hub_resource_group_name = module.hub_vnet.resource_group_name
  hub_firewall_private_ip = module.hub_vnet.firewall_private_ip
  tags                    = local.tags
}

module "aks" {
  source                     = "../../modules/aks"
  cluster_name               = "aks-txp-${local.environment}"
  location                   = var.location
  resource_group_name        = module.spoke_vnet.resource_group_name
  aks_subnet_id              = module.spoke_vnet.aks_subnet_id
  kubernetes_version         = "1.29"
  environment                = local.environment
  tenant_id                  = var.tenant_id
  log_analytics_workspace_id = module.hub_vnet.log_analytics_workspace_id
  system_node_vm_size        = "Standard_D8s_v5"
  system_node_min_count      = 3
  system_node_max_count      = 6
  user_node_min_count        = 2
  user_node_max_count        = 20
  tags                       = local.tags
}

module "nsg_workload" {
  source              = "../../modules/nsg"
  nsg_name            = "nsg-workload-${local.environment}"
  location            = var.location
  resource_group_name = module.spoke_vnet.resource_group_name
  subnet_ids          = [module.spoke_vnet.workload_subnet_id]
  enable_aks_rules    = true
  tags                = local.tags
}

module "azure_policy" {
  source            = "../../modules/azure-policy"
  resource_group_id = "/subscriptions/${var.subscription_id}/resourceGroups/rg-spoke-${local.environment}"
  deny_public_ip    = true
  allowed_locations = ["uksouth", "ukwest"]
}
