from locust import HttpUser, task, between
import random


class ObjectUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        self.object_ids = []
        for i in range(3):
            self.create_object_ids()

    def create_object_ids(self):
        response = self.client.post(
            '/object',
            json={'name': 'test', 'data': {'test': 'load', 'desc': 'performance'}}
        )
        self.object_ids.append(response.json()['id'])

    @task(3)
    def get_all_objects(self):
        self.client.get('/object')

    @task(1)
    def get_object_id(self):
        self.client.get(f'/object/{self.object_ids[0]}')

    @task(2)
    def get_object_isd(self):
        self.client.get(f'/object/{random.choice(self.object_ids)}')

    def on_stop(self):
        for object_id in self.object_ids:
            self.client.delete(f'/object/{object_id}')
