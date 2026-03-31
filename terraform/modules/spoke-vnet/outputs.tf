output "vnet_id" {
  value = azurerm_virtual_network.spoke.id
}

output "aks_subnet_id" {
  value = azurerm_subnet.aks.id
}

output "workload_subnet_id" {
  value = azurerm_subnet.workload.id
}

output "resource_group_name" {
  value = azurerm_resource_group.spoke.name
}
