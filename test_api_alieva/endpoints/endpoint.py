import allure



class Endpoint:
    url = 'http://objapi.course.qa-practice.com/object'
    headers = {'Content-Type': 'application/json'}
    full_response = None
    json_response_from_service = None


    @allure.step('check status code is ok')
    def check_status_code_ok(self):
        assert self.full_response.status_code == 200

    @allure.step('check status name is match')
    def check_name_is_correct(self, name):
        assert self.json_response_from_service['name'] == name, 'Name is not correct'

    @allure.step('Check that id is correct')
    def check_id_is_correct(self, object_id):
        assert self.json_response_from_service['id'] == object_id, 'Id is not correct'

    @allure.step('Check that data test field is correct')
    def check_data_test_is_correct(self, value):
        assert self.json_response_from_service['data']['test'] == value, 'Data test is not correct'

