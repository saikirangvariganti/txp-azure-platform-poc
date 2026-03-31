"""Tests for governance policy and RBAC configurations."""
import os
import json
import pytest


@pytest.fixture
def require_tags_policy(governance_dir):
    path = os.path.join(governance_dir, "policies", "require-tags.json")
    with open(path, "r") as f:
        return json.load(f)


@pytest.fixture
def deny_public_policy(governance_dir):
    path = os.path.join(governance_dir, "policies", "deny-public-endpoints.json")
    with open(path, "r") as f:
        return json.load(f)


@pytest.fixture
def rbac_assignments(governance_dir):
    path = os.path.join(governance_dir, "rbac", "role-assignments.json")
    with open(path, "r") as f:
        return json.load(f)


class TestGovernancePolicies:
    def test_require_tags_has_effect(self, require_tags_policy):
        effect = require_tags_policy["properties"]["policyRule"]["then"]["effect"]
        assert effect == "deny", "Tag policy must use deny effect"

    def test_require_tags_checks_environment(self, require_tags_policy):
        params = require_tags_policy["properties"]["parameters"]
        assert "tagName1" in params
        assert params["tagName1"]["defaultValue"] == "environment"

    def test_deny_public_endpoints_effect(self, deny_public_policy):
        effect = deny_public_policy["properties"]["policyRule"]["then"]["effect"]
        assert effect == "deny"

    def test_deny_public_covers_storage(self, deny_public_policy):
        rule = json.dumps(deny_public_policy["properties"]["policyRule"])
        assert "Microsoft.Storage/storageAccounts" in rule

    def test_deny_public_covers_sql(self, deny_public_policy):
        rule = json.dumps(deny_public_policy["properties"]["policyRule"])
        assert "Microsoft.Sql/servers" in rule

    def test_rbac_has_assignments(self, rbac_assignments):
        assignments = rbac_assignments["roleAssignments"]
        assert len(assignments) >= 4, "Must have at least 4 role assignments"

    def test_rbac_has_reader_role(self, rbac_assignments):
        roles = [a["roleDefinitionName"] for a in rbac_assignments["roleAssignments"]]
        assert "Reader" in roles, "Must have a Reader role for audit"

    def test_rbac_has_aks_admin(self, rbac_assignments):
        roles = [a["roleDefinitionName"] for a in rbac_assignments["roleAssignments"]]
        assert any("Kubernetes" in r for r in roles), \
            "Must have AKS admin role"

    def test_rbac_key_vault_access(self, rbac_assignments):
        roles = [a["roleDefinitionName"] for a in rbac_assignments["roleAssignments"]]
        assert any("Key Vault" in r for r in roles), \
            "Must have Key Vault access role for AKS"
