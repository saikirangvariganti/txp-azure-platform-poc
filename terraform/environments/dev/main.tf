###############################################################################
# Dev Environment — Azure Landing Zone Composition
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
    storage_account_name = "sttxpterraformdev"
    container_name       = "tfstate"
    key                  = "dev.terraform.tfstate"
  }
}

provider "azurerm" {
  features {}
}

locals {
  environment = "dev"
  tags = {
    environment = "dev"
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
  tags                = local.tags
}

module "spoke_vnet" {
  source                  = "../../modules/spoke-vnet"
  resource_group_name     = "rg-spoke-${local.environment}"
  vnet_name               = "vnet-spoke-${local.environment}"
  location                = var.location
  address_space           = ["10.1.0.0/16"]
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
  system_node_min_count      = 2
  system_node_max_count      = 3
  user_node_min_count        = 1
  user_node_max_count        = 5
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
