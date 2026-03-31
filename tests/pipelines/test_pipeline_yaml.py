"""Tests for Azure DevOps pipeline YAML files."""
import os
import pytest
import yaml


@pytest.fixture
def infra_pipeline(pipelines_dir):
    path = os.path.join(pipelines_dir, "azure-devops-infra.yml")
    with open(path, "r") as f:
        return yaml.safe_load(f)


@pytest.fixture
def app_pipeline(pipelines_dir):
    path = os.path.join(pipelines_dir, "azure-devops-app.yml")
    with open(path, "r") as f:
        return yaml.safe_load(f)


class TestInfraPipeline:
    def test_trigger_on_main(self, infra_pipeline):
        branches = infra_pipeline["trigger"]["branches"]["include"]
        assert "main" in branches

    def test_has_validate_stage(self, infra_pipeline):
        stage_names = [s["stage"] for s in infra_pipeline["stages"]]
        assert "Validate" in stage_names

    def test_has_plan_stage(self, infra_pipeline):
        stage_names = [s["stage"] for s in infra_pipeline["stages"]]
        assert "Plan" in stage_names

    def test_has_apply_stage(self, infra_pipeline):
        stage_names = [s["stage"] for s in infra_pipeline["stages"]]
        assert "Apply" in stage_names

    def test_apply_depends_on_plan(self, infra_pipeline):
        apply_stage = [s for s in infra_pipeline["stages"]
                       if s["stage"] == "Apply"][0]
        assert apply_stage["dependsOn"] == "Plan"


class TestAppPipeline:
    def test_has_build_stage(self, app_pipeline):
        stage_names = [s["stage"] for s in app_pipeline["stages"]]
        assert "Build" in stage_names

    def test_has_deploy_stage(self, app_pipeline):
        stage_names = [s["stage"] for s in app_pipeline["stages"]]
        assert "Deploy" in stage_names

    def test_deploy_depends_on_build(self, app_pipeline):
        deploy_stage = [s for s in app_pipeline["stages"]
                        if s["stage"] == "Deploy"][0]
        assert deploy_stage["dependsOn"] == "Build"
