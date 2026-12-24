import allure
import requests

from test_api_alieva.endpoints.endpoint import Endpoint


class GetObject(Endpoint):

    @allure.step('Get object by id')
    def get_object(self, object_id):
        self.full_response = requests.get(f'{self.url}/{object_id}')
        self.json_response_from_service = self.full_response.json()
        return self.full_response
