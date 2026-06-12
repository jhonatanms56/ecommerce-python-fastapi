import urllib.request
import json
import ssl

api_posts = "https://jsonplaceholder.typicode.com/posts"
context = ssl._create_unverified_context()
try:
    response = urllib.request.urlopen(api_posts, context=context)
    data = response.read()
    json_data = json.loads(data.decode("utf-8"))
    print(json_data)
    response.close()
except Exception as e:
    print(f"There was an error ", e)