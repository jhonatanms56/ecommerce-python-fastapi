class API:
    def __init__(self, api_key, url, prompt):
        self.api_key = api_key
        self.url = url
        self.prompt = prompt

    def call(self):
        print(f"hola {self.api_key}")

test = API("1234","http", "myprompt")
test.call()