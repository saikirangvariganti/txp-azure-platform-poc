"""Tests for Hub VNet Terraform module."""
import os
import pytest
import hcl2


@pytest.fixture
def hub_main(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "hub-vnet", "main.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


@pytest.fixture
def hub_vars(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "hub-vnet", "variables.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


class TestHubVNetModule:
    def test_resource_group_exists(self, hub_main):
        resources = [r for r in hub_main.get("resource", [])
                     if "azurerm_resource_group" in r]
        assert len(resources) > 0, "Hub module must define a resource group"

    def test_vnet_exists(self, hub_main):
        resources = [r for r in hub_main.get("resource", [])
                     if "azurerm_virtual_network" in r]
        assert len(resources) > 0, "Hub module must define a virtual network"

    def test_firewall_subnet_exists(self, hub_main):
        subnets = [r for r in hub_main.get("resource", [])
                   if "azurerm_subnet" in r]
        subnet_names = []
        for s in subnets:
            for key, val in s.get("azurerm_subnet", {}).items():
                if isinstance(val, list):
                    for v in val:
                        subnet_names.append(v.get("name", ""))
                elif isinstance(val, dict):
                    subnet_names.append(val.get("name", ""))
        assert any("Firewall" in n for n in subnet_names), \
            "Hub must have AzureFirewallSubnet"

    def test_firewall_exists(self, hub_main):
        resources = [r for r in hub_main.get("resource", [])
                     if "azurerm_firewall" in r]
        assert len(resources) > 0, "Hub module must define Azure Firewall"

    def test_bastion_exists(self, hub_main):
        resources = [r for r in hub_main.get("resource", [])
                     if "azurerm_bastion_host" in r]
        assert len(resources) > 0, "Hub module must define Azure Bastion"

    def test_log_analytics_exists(self, hub_main):
        resources = [r for r in hub_main.get("resource", [])
                     if "azurerm_log_analytics_workspace" in r]
        assert len(resources) > 0, "Hub must define Log Analytics workspace"

    def test_location_variable_has_default(self, hub_vars):
        variables = hub_vars.get("variable", [])
        location_vars = [v for v in variables if "location" in v]
        assert len(location_vars) > 0
        loc = location_vars[0]["location"]
        if isinstance(loc, list):
            loc = loc[0]
        assert "default" in loc, "location should have a default value"
