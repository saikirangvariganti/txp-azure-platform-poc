"""Tests for AKS Terraform module."""
import os
import pytest
import hcl2


@pytest.fixture
def aks_main(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "aks", "main.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


@pytest.fixture
def aks_vars(terraform_modules_dir):
    path = os.path.join(terraform_modules_dir, "aks", "variables.tf")
    with open(path, "r") as f:
        return hcl2.load(f)


class TestAKSModule:
    def test_aks_cluster_exists(self, aks_main):
        resources = [r for r in aks_main.get("resource", [])
                     if "azurerm_kubernetes_cluster" in r]
        assert len(resources) > 0, "AKS module must define a Kubernetes cluster"

    def test_user_assigned_identity(self, aks_main):
        resources = [r for r in aks_main.get("resource", [])
                     if "azurerm_user_assigned_identity" in r]
        assert len(resources) > 0, "AKS must use user-assigned managed identity"

    def test_user_node_pool_exists(self, aks_main):
        resources = [r for r in aks_main.get("resource", [])
                     if "azurerm_kubernetes_cluster_node_pool" in r]
        assert len(resources) > 0, "AKS must have a separate user node pool"

    def test_workload_identity_enabled(self, aks_main):
        clusters = [r for r in aks_main.get("resource", [])
                    if "azurerm_kubernetes_cluster" in r]
        for cluster in clusters:
            for _, config in cluster.get("azurerm_kubernetes_cluster", {}).items():
                if isinstance(config, list):
                    config = config[0]
                assert config.get("workload_identity_enabled", False) is True, \
                    "AKS must have workload identity enabled"

    def test_oidc_issuer_enabled(self, aks_main):
        clusters = [r for r in aks_main.get("resource", [])
                    if "azurerm_kubernetes_cluster" in r]
        for cluster in clusters:
            for _, config in cluster.get("azurerm_kubernetes_cluster", {}).items():
                if isinstance(config, list):
                    config = config[0]
                assert config.get("oidc_issuer_enabled", False) is True, \
                    "AKS must have OIDC issuer enabled for workload identity"

    def test_kubernetes_version_variable(self, aks_vars):
        variables = aks_vars.get("variable", [])
        k8s_vars = [v for v in variables if "kubernetes_version" in v]
        assert len(k8s_vars) > 0, "Must have kubernetes_version variable"
