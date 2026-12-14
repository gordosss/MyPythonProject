import requests


class Get_responce:
    def get_url(self, url):
        response = requests.get(url)
        return response


class Check_status:
    def get_status(self, response, expected_status):
        assert response.status_code == expected_status, 'Ошибка статуса'


class JsonParser:
    def get_json(self, response):
        data = response.json()
        return data


class TestPosts:
    def __init__(self, get, status, parser):
        self.get = get
        self.status = status
        self.parser = parser

    def get_all_posts(self):
        response = self.get.get_url('https://dummyjson.com/posts')
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        assert len(data['posts']) == 30, 'Постов не 30'
        print('Получены все посты')


# 5. Создание объектов
get_responce = Get_responce()
check_status = Check_status()
json_parser = JsonParser()

# 6. Передача объектов в TestPosts
tests = TestPosts(get_responce, check_status, json_parser)

# 7. Запуск теста
tests.get_all_posts()