variable "resource_group_name" {
  description = "Name of the hub resource group"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "uksouth"
}

variable "vnet_name" {
  description = "Name of the hub VNet"
  type        = string
}

variable "address_space" {
  description = "Hub VNet address space"
  type        = list(string)
  default     = ["10.0.0.0/16"]
}

variable "firewall_subnet_prefix" {
  description = "Azure Firewall subnet prefix"
  type        = string
  default     = "10.0.1.0/24"
}

variable "bastion_subnet_prefix" {
  description = "Azure Bastion subnet prefix"
  type        = string
  default     = "10.0.2.0/24"
}

variable "gateway_subnet_prefix" {
  description = "VPN Gateway subnet prefix"
  type        = string
  default     = "10.0.3.0/24"
}

variable "firewall_sku_tier" {
  description = "Azure Firewall SKU tier"
  type        = string
  default     = "Standard"
}

variable "log_retention_days" {
  description = "Log Analytics retention in days"
  type        = number
  default     = 30
}

variable "tags" {
  description = "Resource tags"
  type        = map(string)
  default     = {}
}
