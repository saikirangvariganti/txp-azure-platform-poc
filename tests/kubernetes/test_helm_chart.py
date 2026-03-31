"""Tests for Helm chart and Kubernetes manifests."""
import os
import pytest
import yaml


@pytest.fixture
def chart_yaml(kubernetes_dir):
    path = os.path.join(kubernetes_dir, "helm", "azure-ml-app", "Chart.yaml")
    with open(path, "r") as f:
        return yaml.safe_load(f)


@pytest.fixture
def values_yaml(kubernetes_dir):
    path = os.path.join(kubernetes_dir, "helm", "azure-ml-app", "values.yaml")
    with open(path, "r") as f:
        return yaml.safe_load(f)


@pytest.fixture
def namespace_yaml(kubernetes_dir):
    path = os.path.join(kubernetes_dir, "manifests", "namespace.yaml")
    with open(path, "r") as f:
        return yaml.safe_load(f)


class TestHelmChart:
    def test_chart_api_version(self, chart_yaml):
        assert chart_yaml["apiVersion"] == "v2", "Chart must use apiVersion v2"

    def test_chart_has_version(self, chart_yaml):
        assert "version" in chart_yaml
        assert chart_yaml["version"] is not None

    def test_values_has_replicas(self, values_yaml):
        assert values_yaml["replicaCount"] >= 2, \
            "Must have at least 2 replicas for HA"

    def test_values_has_resources(self, values_yaml):
        assert "resources" in values_yaml
        assert "requests" in values_yaml["resources"]
        assert "limits" in values_yaml["resources"]

    def test_autoscaling_enabled(self, values_yaml):
        assert values_yaml["autoscaling"]["enabled"] is True
        assert values_yaml["autoscaling"]["minReplicas"] >= 2

    def test_service_account_created(self, values_yaml):
        assert values_yaml["serviceAccount"]["create"] is True

    def test_workload_identity_annotation(self, values_yaml):
        annotations = values_yaml["serviceAccount"]["annotations"]
        assert "azure.workload.identity/client-id" in annotations

    def test_namespace_yaml(self, namespace_yaml):
        assert namespace_yaml["kind"] == "Namespace"
        assert namespace_yaml["metadata"]["name"] == "ml-workloads"
