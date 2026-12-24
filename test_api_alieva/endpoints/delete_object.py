import allure
import requests

from test_api_alieva.endpoints.endpoint import Endpoint


class DeleteObject(Endpoint):

    @allure.step('delete object')
    def delete_object(self, object_id):
        self.full_response = requests.delete(f'{self.url}/{object_id}')
        return self.full_response
