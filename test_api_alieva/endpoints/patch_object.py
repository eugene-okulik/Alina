import allure
import requests
from test_api_alieva.endpoints.endpoint import Endpoint


class PatchObject(Endpoint):
    @allure.step('Patch object')
    def patch_object(self, object_id, body, headers=None):
        headers = headers if headers else self.headers
        self.full_response = requests.patch(f'{self.url}/{object_id}', json=body, headers=headers)
        self.json_response_from_service = self.full_response.json()
