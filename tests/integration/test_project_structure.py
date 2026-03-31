"""Integration tests — verify overall project structure and completeness."""
import os
import pytest


class TestProjectStructure:
    def test_readme_exists(self, project_root):
        assert os.path.exists(os.path.join(project_root, "README.md"))

    def test_terraform_modules_exist(self, terraform_modules_dir):
        expected = ["hub-vnet", "spoke-vnet", "aks", "nsg", "azure-policy"]
        for module in expected:
            path = os.path.join(terraform_modules_dir, module, "main.tf")
            assert os.path.exists(path), f"Missing Terraform module: {module}"

    def test_terraform_environments_exist(self, project_root):
        for env in ["dev", "prod"]:
            path = os.path.join(project_root, "terraform", "environments", env, "main.tf")
            assert os.path.exists(path), f"Missing environment: {env}"

    def test_bicep_template_exists(self, bicep_dir):
        path = os.path.join(bicep_dir, "modules", "ml-workspace.bicep")
        assert os.path.exists(path), "Missing Bicep ML workspace template"

    def test_bicep_parameters_exist(self, bicep_dir):
        path = os.path.join(bicep_dir, "parameters", "dev.json")
        assert os.path.exists(path), "Missing Bicep dev parameters"

    def test_pipeline_files_exist(self, pipelines_dir):
        for pipeline in ["azure-devops-infra.yml", "azure-devops-app.yml"]:
            path = os.path.join(pipelines_dir, pipeline)
            assert os.path.exists(path), f"Missing pipeline: {pipeline}"

    def test_helm_chart_exists(self, kubernetes_dir):
        path = os.path.join(kubernetes_dir, "helm", "azure-ml-app", "Chart.yaml")
        assert os.path.exists(path), "Missing Helm Chart.yaml"

    def test_helm_templates_exist(self, kubernetes_dir):
        templates_dir = os.path.join(kubernetes_dir, "helm", "azure-ml-app", "templates")
        expected = ["deployment.yaml", "service.yaml", "hpa.yaml"]
        for tmpl in expected:
            assert os.path.exists(os.path.join(templates_dir, tmpl)), \
                f"Missing Helm template: {tmpl}"

    def test_governance_policies_exist(self, governance_dir):
        policies = ["require-tags.json", "deny-public-endpoints.json"]
        for policy in policies:
            path = os.path.join(governance_dir, "policies", policy)
            assert os.path.exists(path), f"Missing policy: {policy}"

    def test_rbac_config_exists(self, governance_dir):
        path = os.path.join(governance_dir, "rbac", "role-assignments.json")
        assert os.path.exists(path), "Missing RBAC role assignments"

    def test_minimum_file_count(self, project_root):
        file_count = 0
        for root, dirs, files in os.walk(project_root):
            # Skip __pycache__ and .git
            dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
            file_count += len(files)
        assert file_count >= 20, f"Project must have 20+ files, found {file_count}"
