"""Tests for Azure Policy Terraform module."""
import os
import pytest
import hcl2


@pytest.fixture
def policy_main(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "azure-policy", "main.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


class TestAzurePolicyModule:
    def test_tag_policy_exists(self, policy_main):
        resources = [r for r in policy_main.get("resource", [])
                     if "azurerm_resource_group_policy_assignment" in r]
        assignment_names = []
        for res in resources:
            for key in res.get("azurerm_resource_group_policy_assignment", {}).keys():
                assignment_names.append(key)
        assert any("tag" in n.lower() for n in assignment_names), \
            "Must have a tag enforcement policy"

    def test_allowed_locations_policy(self, policy_main):
        resources = [r for r in policy_main.get("resource", [])
                     if "azurerm_resource_group_policy_assignment" in r]
        assignment_names = []
        for res in resources:
            for key in res.get("azurerm_resource_group_policy_assignment", {}).keys():
                assignment_names.append(key)
        assert any("location" in n.lower() for n in assignment_names), \
            "Must have allowed locations policy"

    def test_vm_sku_policy(self, policy_main):
        resources = [r for r in policy_main.get("resource", [])
                     if "azurerm_resource_group_policy_assignment" in r]
        assignment_names = []
        for res in resources:
            for key in res.get("azurerm_resource_group_policy_assignment", {}).keys():
                assignment_names.append(key)
        assert any("vm" in n.lower() or "sku" in n.lower() for n in assignment_names), \
            "Must have VM SKU restriction policy"

    def test_custom_encryption_policy(self, policy_main):
        resources = [r for r in policy_main.get("resource", [])
                     if "azurerm_policy_definition" in r]
        assert len(resources) > 0, "Must define custom encryption policy"
