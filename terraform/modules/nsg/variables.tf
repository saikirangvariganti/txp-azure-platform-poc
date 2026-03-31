variable "nsg_name" {
  type = string
}

variable "location" {
  type    = string
  default = "uksouth"
}

variable "resource_group_name" {
  type = string
}

variable "allowed_source_prefix" {
  type    = string
  default = "VirtualNetwork"
}

variable "enable_aks_rules" {
  type    = bool
  default = false
}

variable "aks_api_authorized_range" {
  type    = string
  default = "10.0.0.0/8"
}

variable "subnet_ids" {
  type    = list(string)
  default = []
}

variable "tags" {
  type    = map(string)
  default = {}
}
