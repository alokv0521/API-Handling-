import requests
from dotenv import load_dotenv
import os

load_dotenv()
# from urlInput import url
# url="https://api.freeapi.app/api/v1/public/randomusers"
url=os.getenv('URL')

response=requests.get(url)