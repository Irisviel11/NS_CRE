from nscre.api.client import NationStatesClient


def test_client_has_user_agent():
    client = NationStatesClient()
    assert "User-Agent" in client.session.headers
