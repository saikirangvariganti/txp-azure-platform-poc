variable "resource_group_name" {
  type = string
}

variable "location" {
  type    = string
  default = "uksouth"
}

variable "vnet_name" {
  type = string
}

variable "address_space" {
  type    = list(string)
  default = ["10.1.0.0/16"]
}

variable "workload_subnet_prefix" {
  type    = string
  default = "10.1.1.0/24"
}

variable "aks_subnet_prefix" {
  type    = string
  default = "10.1.2.0/22"
}

variable "hub_vnet_id" {
  type = string
}

variable "hub_vnet_name" {
  type = string
}

variable "hub_resource_group_name" {
  type = string
}

variable "hub_firewall_private_ip" {
  type = string
}

variable "use_remote_gateways" {
  type    = bool
  default = false
}

variable "tags" {
  type    = map(string)
  default = {}
}
