import requests


class Get_response:
    def get_url(self, url):
        response = requests.get(url)
        return response


class Check_status:
    def get_status(self, response, expected_status):
        assert response.status_code == expected_status, "Неверный статус"


class JsonParser:
    def get_json(self, response):
        data = response.json()
        return data


class TestPosts:
    def __init__(self, get, status, parser) -> None:
        self.get = get
        self.status = status
        self.parser = parser

    def get_all_posts(self):
        response = self.get.get_url("https://dummyjson.com/posts")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)

        # print(data) — весь словарь: ключи и значения
        # print(data.keys()) — только ключи
        # print(type(data['posts'])) — тип значения по ключу posts

        assert len(data["posts"]) == 30, "Ошибка, постов не 30"
        print("Получены все посты")

    def get_a_single_posts(self, single):
        response = self.get.get_url(f"https://dummyjson.com/posts/{single}")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)

        assert isinstance(data, dict), "Словарь не был возвращен"
        assert data["id"] == single, "Неверный ID словаря"

        print("Проверка на ID поста была успешно завершена")

    def search_posts(self):
        response = self.get.get_url("https://dummyjson.com/posts/search?q=love")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)

        for post in data["posts"]:
            assert "love" in post["title"].lower() or "love" in post["body"].lower(), (
                "Нет нужного поста"
            )

        print("Нужный пост был найден")

    def limit_and_skip_posts(self):
        response = self.get.get_url(
            "https://dummyjson.com/posts?limit=10&skip=10&select=title,reactions,userId"
        )
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        # print(data)
        assert len(data["posts"]) == 10, "Неверное колличество постов"
        assert data["skip"] == 10, "Неверное колличество пропусков"
        print("Проверка limit_and_skip завершена успешно")

    def sort_posts(self):
        response = self.get.get_url(
            "https://dummyjson.com/posts?sortBy=title&order=asc"
        )
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        # titles = [post['title'] for post in data['posts']]
        titles = []
        for post in data["posts"]:
            titles.append(post["title"])
        assert titles == sorted(titles), "Список отсортирован не по возрастанию"

    def get_all_posts_tags(self):
        response = self.get.get_url("https://dummyjson.com/posts/tags")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        tag_names = []
        for tag in data:
            tag_names.append(tag["name"])
        expected_tags = ["History", "American", "Crime", "French", "Fiction", "English"]
        for expected in expected_tags:
            assert expected in tag_names, f"Нет нужного тега: {expected}"
        print("Получены все теги")

    def get_posts_tag_list(self):
        response = self.get.get_url("https://dummyjson.com/posts/tag-list")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        assert data != [], "Пустой список"
        example_tags = [
            "history",
            "american",
            "crime",
            "french",
            "fiction",
            "english",
            "magical",
            "mystery",
            "love",
            "classic",
            "memory",
            "nostalgia",
            "nature",
            "tranquility",
            "life",
            "books",
        ]
        for tag in example_tags:
            assert tag in data, (
                "Нет нужного тега"
            )  # Я тут не очень понял, что именно нужно
        print("Тег был получен")

    def get_posts_by_a_tag(self):
        response = self.get.get_url("https://dummyjson.com/posts/tag/life")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        for posts in data["posts"]:
            assert "life" in [tag.lower() for tag in posts["tags"]], (
                "Ошибка. Тэг должен быть life"
            )  # тут мне уже нейронка подсказала
        print("Тэг был получен. Проверка завершена")

    def get_all_posts_by_user_id(self, ID):
        response = self.get.get_url(f"https://dummyjson.com/posts/user/{ID}")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        for id in data["posts"]:
            assert id["userId"] == ID, "Неправильный ID"
        print("Все посты user_id проверны успешно")

    def get_posts_comments(self):
        response = self.get.get_url("https://dummyjson.com/posts/1/comments")
        self.status.get_status(response, 200)
        data = self.parser.get_json(response)
        for comment in data["comments"]:
            assert comment["postId"] == 1, "Неверн указан postId"
        print("Проверка получения postId была завершена успешно")


get_response = Get_response()
check_status = Check_status()
json_parser = JsonParser()

tests = TestPosts(get_response, check_status, json_parser)

tests.get_all_posts()
tests.get_a_single_posts(5)
tests.search_posts()
tests.limit_and_skip_posts()
tests.sort_posts()
tests.get_all_posts_tags()
tests.get_posts_tag_list()
tests.get_posts_by_a_tag()
tests.get_all_posts_by_user_id(5)
tests.get_posts_comments()
