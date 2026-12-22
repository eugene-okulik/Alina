import requests
import allure
from test_api_alieva.endpoints.endpoint import Endpoint


class CreateObject(Endpoint):
    object_id = None

    @allure.step('Create new object')
    def create_new_object(self, body, headers=None):
        headers = headers if headers else self.headers
        self.full_response = requests.post(
            self.url,
            json=body,
            headers=headers
        )
        self.json_response_from_service = self.full_response.json()
        self.object_id = self.json_response_from_service['id']
        return self.full_response
