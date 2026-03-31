"""Tests for NSG Terraform module."""
import os
import pytest
import hcl2


@pytest.fixture
def nsg_main(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "nsg", "main.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


class TestNSGModule:
    def test_nsg_resource_exists(self, nsg_main):
        resources = [r for r in nsg_main.get("resource", [])
                     if "azurerm_network_security_group" in r]
        assert len(resources) > 0, "NSG module must define a network security group"

    def test_deny_all_inbound_rule(self, nsg_main):
        rules = [r for r in nsg_main.get("resource", [])
                 if "azurerm_network_security_rule" in r]
        rule_names = []
        for rule in rules:
            for _, config in rule.get("azurerm_network_security_rule", {}).items():
                if isinstance(config, list):
                    config = config[0]
                rule_names.append(config.get("name", ""))
        assert any("deny" in n.lower() for n in rule_names), \
            "NSG must have a deny-all inbound rule"

    def test_https_inbound_rule(self, nsg_main):
        rules = [r for r in nsg_main.get("resource", [])
                 if "azurerm_network_security_rule" in r]
        rule_names = []
        for rule in rules:
            for _, config in rule.get("azurerm_network_security_rule", {}).items():
                if isinstance(config, list):
                    config = config[0]
                rule_names.append(config.get("name", ""))
        assert any("https" in n.lower() for n in rule_names), \
            "NSG must allow HTTPS inbound"

    def test_subnet_association(self, nsg_main):
        assocs = [r for r in nsg_main.get("resource", [])
                  if "azurerm_subnet_network_security_group_association" in r]
        assert len(assocs) > 0, "NSG must have subnet association"
