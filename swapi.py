import requests
from pathlib import Path


class APIRequester:

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()

    def get(self, extra_url=''):
        try:
            extra_url = extra_url.lstrip('/')
            url = f'{self.base_url}/{extra_url}'
            response = self.session.get(url, timeout=5)
            response.raise_for_status()
            return response
        except requests.RequestException:
            text_error = 'Возникла ошибка при выполнении запроса'
            print(text_error)
            return text_error


class SWRequester(APIRequester):

    def __init__(self, base_url):
        super().__init__(base_url)

    def get_sw_categories(self):
        response = self.get('')
        if isinstance(response, str):
            return response
        else:
            return response.json().keys()

    def get_sw_info(self, sw_type):
        response = self.get(f'{sw_type}/')
        if isinstance(response, str):
            return response
        else:
            return response.text


def save_sw_data():
    url = 'https://swapi.dev/api'
    # url = 'https://swapi.py4e.com/api/'
    # url = 'https://www.swapi.tech/api/'
    sw_requester = SWRequester(url)
    Path('data').mkdir(exist_ok=True)
    sw_categories = sw_requester.get_sw_categories()
    if isinstance(sw_categories, str):
        answer_for_request = sw_categories
        return answer_for_request
    else:
        for sw_category in sw_categories:
            category_text = sw_requester.get_sw_info(sw_category)
            if str.find(category_text, 'Возникла') == -1:
                with open('data' + '/' + sw_category + '.txt', 'w') as f:
                    f.write(category_text)
                print(f'Данные для категории {sw_category} успешно сохранены!')
            else:
                print(f'При сохранении {sw_category} произошла ошибка!')


save_sw_data()
