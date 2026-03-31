"""Tests for Spoke VNet Terraform module."""
import os
import pytest
import hcl2


@pytest.fixture
def spoke_main(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "spoke-vnet", "main.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


class TestSpokeVNetModule:
    def test_vnet_peering_to_hub(self, spoke_main):
        resources = [r for r in spoke_main.get("resource", [])
                     if "azurerm_virtual_network_peering" in r]
        assert len(resources) >= 2, \
            "Spoke must have bidirectional VNet peering (spoke-to-hub and hub-to-spoke)"

    def test_route_table_exists(self, spoke_main):
        resources = [r for r in spoke_main.get("resource", [])
                     if "azurerm_route_table" in r]
        assert len(resources) > 0, "Spoke must have route table for hub firewall"

    def test_aks_subnet_exists(self, spoke_main):
        subnets = [r for r in spoke_main.get("resource", [])
                   if "azurerm_subnet" in r]
        subnet_names = []
        for s in subnets:
            for key, val in s.get("azurerm_subnet", {}).items():
                if isinstance(val, list):
                    for v in val:
                        subnet_names.append(v.get("name", ""))
                elif isinstance(val, dict):
                    subnet_names.append(val.get("name", ""))
        assert any("aks" in n.lower() for n in subnet_names), \
            "Spoke must have an AKS subnet"

    def test_forwarded_traffic_enabled(self, spoke_main):
        peerings = [r for r in spoke_main.get("resource", [])
                    if "azurerm_virtual_network_peering" in r]
        for peering in peerings:
            for _, configs in peering.get("azurerm_virtual_network_peering", {}).items():
                if isinstance(configs, list):
                    configs = configs[0]
                assert configs.get("allow_forwarded_traffic", False) is True, \
                    "VNet peering must allow forwarded traffic"
