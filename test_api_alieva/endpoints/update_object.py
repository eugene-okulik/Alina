import requests
import allure
from test_api_alieva.endpoints.endpoint import Endpoint

class UpdateObject(Endpoint):
    @allure.step('Update object')
    def update_object(self, object_id, body, headers=None):
        headers = headers if headers else self.headers
        self.full_response = requests.put(f'{self.url}/{object_id}', json=body, headers=headers)
        self.json_response_from_service = self.full_response.json()


