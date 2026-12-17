import pytest
from validatedpatterns_tests.interop import application, components, subscription


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG"],
    indirect=True,
)
def test_subscription_status_hub(openshift_dyn_client):
    expected_subs = {
        "openshift-gitops-operator": ["openshift-gitops-operator"],
        "advanced-cluster-management": ["open-cluster-management"],
        "multicluster-engine": ["multicluster-engine"],
    }
    subscription.assert_subscription_status(openshift_dyn_client, expected_subs)


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_SPOKECONFIG"],
    indirect=True,
)
def test_subscription_status_spoke(openshift_dyn_client):
    expected_subs = {
        "openshift-gitops-operator": ["openshift-gitops-operator"],
    }

    subscription.assert_subscription_status(openshift_dyn_client, expected_subs)


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG", "VP_SPOKECONFIG"],
    indirect=True,
)
def test_site_reachable(openshift_dyn_client):

    components.assert_site_reachable(openshift_dyn_client)


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG"],
    indirect=True,
)
def test_pod_status_hub(openshift_dyn_client):
    projects = [
        "patterns-operator",
        "open-cluster-management",
        "open-cluster-management-hub",
        "openshift-gitops",
    ]

    components.assert_pod_status(openshift_dyn_client, projects, skip_check=[])


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_SPOKECONFIG"],
    indirect=True,
)
def test_pod_status_spoke(openshift_dyn_client):
    projects = [
        "open-cluster-management-agent",
        "open-cluster-management-agent-addon",
        "openshift-gitops",
        "apps-gitops",
        "cert-manager-operator",
        "external-secrets-operator",
    ]

    components.assert_pod_status(openshift_dyn_client, projects, skip_check=[])


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG"],
    indirect=True,
)
def test_managed_clusters(openshift_dyn_client):
    components.assert_managed_clusters(openshift_dyn_client, ["py-dev-config"])


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG", "VP_SPOKECONFIG"],
    indirect=True,
)
def test_argocd_reachable(openshift_dyn_client):
    components.assert_argocd_reachable(openshift_dyn_client)


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_HUBCONFIG"],
    indirect=True,
)
def test_argocd_applications_health_hub(openshift_dyn_client):
    application.assert_argocd_applications(openshift_dyn_client, ["openshift-gitops"])


@pytest.mark.parametrize(
    "openshift_dyn_client",
    ["VP_SPOKECONFIG"],
    indirect=True,
)
def test_argocd_applications_health_spoke(openshift_dyn_client):
    application.assert_argocd_applications(
        openshift_dyn_client, ["openshift-gitops", "apps-gitops"]
    )
