import pytest


from test_api_alieva.endpoints.create_object import CreateObject
from test_api_alieva.endpoints.delete_object import DeleteObject
from test_api_alieva.endpoints.get_object import GetObject
from test_api_alieva.endpoints.update_object import UpdateObject
from test_api_alieva.endpoints.patch_object import PatchObject


@pytest.fixture()
def create_object_endpoint():
    return CreateObject()


@pytest.fixture()
def delete_object_endpoint():
    return DeleteObject()


@pytest.fixture()
def object_id(create_object_endpoint, delete_object_endpoint):
    body = {"name": "Object Test", "data": {"test": "Body data 1", "desc": "Data 1"}}
    create_object_endpoint.create_new_object(body)
    yield create_object_endpoint.object_id
    delete_object_endpoint.delete_object(create_object_endpoint.object_id)


@pytest.fixture()
def object_id_without_delete(create_object_endpoint):
    body = {"name": "Object Test", "data": {"test": "Body data 1", "desc": "Data 1"}}
    create_object_endpoint.create_new_object(body)
    return create_object_endpoint.object_id


@pytest.fixture()
def get_object_endpoint():
    return GetObject()


@pytest.fixture()
def update_object_endpoint():
    return UpdateObject()


@pytest.fixture()
def patch_object_endpoint():
    return PatchObject()
