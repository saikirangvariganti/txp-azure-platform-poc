"""Tests for Bicep ML Workspace template."""
import os
import pytest


@pytest.fixture
def bicep_content(bicep_dir):
    path = os.path.join(bicep_dir, "modules", "ml-workspace.bicep")
    with open(path, "r") as f:
        return f.read()


@pytest.fixture
def dev_params(bicep_dir):
    import json
    path = os.path.join(bicep_dir, "parameters", "dev.json")
    with open(path, "r") as f:
        return json.load(f)


class TestMLWorkspaceBicep:
    def test_ml_workspace_resource(self, bicep_content):
        assert "Microsoft.MachineLearningServices/workspaces" in bicep_content, \
            "Bicep must define ML workspace resource"

    def test_gpu_compute_cluster(self, bicep_content):
        assert "gpu-cluster" in bicep_content, \
            "Bicep must define GPU compute cluster"

    def test_cpu_compute_cluster(self, bicep_content):
        assert "cpu-cluster" in bicep_content, \
            "Bicep must define CPU compute cluster"

    def test_storage_account(self, bicep_content):
        assert "Microsoft.Storage/storageAccounts" in bicep_content, \
            "Bicep must define storage account for ML workspace"

    def test_key_vault(self, bicep_content):
        assert "Microsoft.KeyVault/vaults" in bicep_content, \
            "Bicep must define Key Vault for ML workspace"

    def test_container_registry(self, bicep_content):
        assert "Microsoft.ContainerRegistry/registries" in bicep_content, \
            "Bicep must define container registry"

    def test_tls_enforcement(self, bicep_content):
        assert "TLS1_2" in bicep_content, \
            "Storage must enforce TLS 1.2"

    def test_soft_delete_enabled(self, bicep_content):
        assert "enableSoftDelete" in bicep_content, \
            "Key Vault must have soft delete enabled"

    def test_dev_params_valid(self, dev_params):
        params = dev_params.get("parameters", {})
        assert "location" in params
        assert "environment" in params
        assert params["environment"]["value"] == "dev"
