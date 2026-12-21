from concurrent.futures import ThreadPoolExecutor

import pytest

from thehive4py import TheHiveApi


@pytest.fixture(autouse=True)
def auto_reset_hive_instance():
    """Override the live-instance reset: these tests need no TheHive server."""


def make_client(**kwargs):
    return TheHiveApi(url="http://thehive.local/", apikey="secret", **kwargs)


def test_with_organisation_binds_header_without_touching_original():
    hive = make_client(organisation="default-org")
    tenant = hive.with_organisation("tenant-a")

    assert tenant.session_organisation == "tenant-a"
    assert hive.session_organisation == "default-org"
    assert tenant.session is not hive.session
    assert tenant.case._session is tenant.session

    other = tenant.with_organisation("tenant-b")
    assert other.session_organisation == "tenant-b"
    assert tenant.session_organisation == "tenant-a"


def test_with_organisation_inherits_settings_and_shares_adapters():
    hive = make_client(verify=False)
    tenant = hive.with_organisation("tenant-a")

    assert tenant.session.hive_url == hive.session.hive_url
    assert tenant.session.verify is False
    assert tenant.session.headers["Authorization"] == "Bearer secret"
    for prefix, adapter in hive.session.adapters.items():
        assert tenant.session.adapters[prefix] is adapter


def test_closing_a_copy_keeps_the_original_adapters_open(monkeypatch):
    hive = make_client()
    closed = []
    for adapter in hive.session.adapters.values():
        monkeypatch.setattr(adapter, "close", lambda: closed.append(True))

    hive.with_organisation("tenant-a").session.close()
    assert not closed

    hive.session.close()
    assert closed


def test_with_organisation_is_thread_safe():
    hive = make_client()
    tenants = [hive.with_organisation(f"tenant-{i}") for i in range(2)]

    def read_org(tenant):
        return tenant.session_organisation

    with ThreadPoolExecutor() as executor:
        results = list(executor.map(read_org, tenants * 20))

    assert results == ["tenant-0", "tenant-1"] * 20
    assert hive.session_organisation is None
