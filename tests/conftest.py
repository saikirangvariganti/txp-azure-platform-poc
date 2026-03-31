"""Shared test fixtures for Azure Platform Engineering POC tests."""
import pytest
import json
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture
def project_root():
    return PROJECT_ROOT


@pytest.fixture
def terraform_modules_dir():
    return os.path.join(PROJECT_ROOT, "terraform", "modules")


@pytest.fixture
def bicep_dir():
    return os.path.join(PROJECT_ROOT, "bicep")


@pytest.fixture
def kubernetes_dir():
    return os.path.join(PROJECT_ROOT, "kubernetes")


@pytest.fixture
def governance_dir():
    return os.path.join(PROJECT_ROOT, "governance")


@pytest.fixture
def pipelines_dir():
    return os.path.join(PROJECT_ROOT, "pipelines")


def load_json(path):
    with open(path, "r") as f:
        return json.load(f)
