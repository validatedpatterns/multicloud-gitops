"""Static checks for the dual-clustergroup repository layout."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

CONFIGS = [
    "environments/dev/values-py-dev-config.yaml",
    "environments/dev/values-java-dev-config.yaml",
    "environments/test/values-py-test-config.yaml",
    "environments/test/values-java-test-config.yaml",
    "environments/prod/values-py-prod-config.yaml",
    "environments/prod/values-java-prod-config.yaml",
]

APPS = [
    "environments/dev/values-py-dev-apps.yaml",
    "environments/dev/values-java-dev-apps.yaml",
    "environments/test/values-py-test-apps.yaml",
    "environments/test/values-java-test-apps.yaml",
    "environments/prod/values-py-prod-apps.yaml",
    "environments/prod/values-java-prod-apps.yaml",
]


def test_environment_files_and_root_symlinks():
    for rel in CONFIGS:
        target = ROOT / rel
        assert target.is_file(), rel
        link = ROOT / Path(rel).name
        assert link.is_symlink(), f"{link.name} must symlink to {rel}"
        assert link.resolve() == target.resolve()
    for rel in APPS:
        assert (ROOT / rel).is_file(), rel


def test_hubs_do_not_share_spokes():
    nonprod = (ROOT / "values-foundation1.yaml").read_text()
    prod = (ROOT / "values-foundationX.yaml").read_text()
    assert "py-prod-config" not in nonprod
    assert "java-prod-config" not in nonprod
    assert "py-dev-config" not in prod
    assert "java-test-config" not in prod


<<<<<<< HEAD
def test_hubs_leave_olm_owned_fields_unmanaged():
    for name in ("values-foundation1.yaml", "values-foundationX.yaml"):
        text = (ROOT / name).read_text()
        assert "operatorGroup: false" in text
        assert "kind: MultiClusterHub" in text
        assert "RespectIgnoreDifferences=true" in text
    group = (ROOT / "charts/hub/acm-clusters/templates/operatorgroup.yaml").read_text()
    assert "targetNamespaces:" in group
    assert "open-cluster-management-operator-group" in group


=======
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)
def test_image_tags_match_chart_values():
    pairs = {
        "dev": "dev",
        "test": "qa-1",
        "prod": "release-1",
    }
    for env, tag in pairs.items():
        for workload in ("py", "java"):
<<<<<<< HEAD
            env_text = (
                ROOT / f"environments/{env}/values-{workload}-{env}-apps.yaml"
            ).read_text()
            chart_text = (
                ROOT / f"charts/spoke/{workload}-apps/values-{env}.yaml"
            ).read_text()
=======
            env_text = (ROOT / f"environments/{env}/values-{workload}-{env}-apps.yaml").read_text()
            chart_text = (ROOT / f"charts/spoke/{workload}-apps/values-{env}.yaml").read_text()
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)
            assert f"tag: {tag}" in env_text
            assert f"tag: {tag}" in chart_text


def test_application_charts_do_not_grant_cluster_admin():
    roots = [
        ROOT / "charts/spoke/apps-argocd",
        ROOT / "charts/spoke/apps-bootstrap",
        ROOT / "charts/spoke/py-apps",
        ROOT / "charts/spoke/java-apps",
    ]
    for chart in roots:
        for path in chart.rglob("*"):
            if path.is_file():
                text = path.read_text()
                assert "kind: ClusterRole" not in text, path
                assert "name: cluster-admin" not in text, path


def test_repository_has_no_engagement_names_or_secret_values():
    banned = (
        "mib-",
        "ib-dev",
        "ib-test",
        "ib-prod",
        "Internet Banking",
        "Mobile Internet",
    )
    allowed_name_lines = ("contextDir:", "NORTHWATER_DB")
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        if path == Path(__file__) or path.suffix in {".pyc", ".png", ".woff", ".woff2"}:
            continue
        text = path.read_text(errors="ignore")
        for token in banned:
            assert token not in text, f"{token} in {path}"
        if "northwater" in text.lower():
            for line in text.splitlines():
                if "northwater" in line.lower():
<<<<<<< HEAD
                    assert any(
                        marker in line for marker in allowed_name_lines
                    ), f"unexpected name in {path}: {line.strip()}"
=======
                    assert any(marker in line for marker in allowed_name_lines), (
                        f"unexpected name in {path}: {line.strip()}"
                    )
>>>>>>> 36446c4 (Separate platform and application Argo CD on each spoke.)
