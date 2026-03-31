variable "resource_group_id" {
  type = string
}

variable "required_tag_name" {
  type    = string
  default = "environment"
}

variable "allowed_locations" {
  type    = list(string)
  default = ["uksouth", "ukwest"]
}

variable "allowed_vm_skus" {
  type = list(string)
  default = [
    "Standard_D2s_v5",
    "Standard_D4s_v5",
    "Standard_D8s_v5",
    "Standard_E4s_v5",
    "Standard_NC6s_v3"
  ]
}

variable "deny_public_ip" {
  type    = bool
  default = true
}
