import pytest


TEST_DATA = [
    {"name": "Object Test one", "data": {"test": "Body data 1", "desc": "Data 1"}},
    {"name": "Object Test two", "data": {"test": "Body data 2", "desc": "Data 2"}},
    {"name": "Object Test three", "data": {"test": "Body data 3", "desc": "Data 3"}},
    {"name": "Object Test 4", "data": {"test4": "Body data 4", "desc": "Data 4"}}
]


@pytest.mark.parametrize('body', TEST_DATA)
def test_create_object(create_object_endpoint, body):
    create_object_endpoint.create_new_object(body)
    create_object_endpoint.check_status_code_ok()
    create_object_endpoint.check_name_is_correct(body['name'])


def test_delete_object(delete_object_endpoint, object_id_without_delete):
    delete_object_endpoint.delete_object(object_id_without_delete)
    delete_object_endpoint.check_status_code_ok()


def test_get_object(get_object_endpoint, object_id):
    get_object_endpoint.get_object(object_id)
    get_object_endpoint.check_status_code_ok()
    get_object_endpoint.check_id_is_correct(object_id)


def test_update_object(update_object_endpoint, object_id):
    body = {"name": "Test Name2", "data": {"test": "Update name", "desc": "Trula"}}
    update_object_endpoint.update_object(object_id, body)
    update_object_endpoint.check_status_code_ok()
    update_object_endpoint.check_name_is_correct(body['name'])


def test_patch_object(patch_object_endpoint, object_id):
    body = {"data": {"test": "random text - 0.1", "desc": "Edit 2025"}}
    patch_object_endpoint.patch_object(object_id, body)
    patch_object_endpoint.check_status_code_ok()
    patch_object_endpoint.check_data_test_is_correct(body['data']['test'])
