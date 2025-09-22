import requests
from dotenv import load_dotenv
import os

load_dotenv()
url=os.getenv('URL')

def fetch_url(url):
    try:
        response=requests.get(url)
        return response
    except Exception as e:
        print("something went wrong", e)
        return None
    

def json_parse(response):
    if response is None:
        return None
    try:
        response=response.json()
        return response
    except Exception as e:
        print("something wrong with parsing the response to json, please check the type of response before parsing")
        return None
    
def data_processing(response):
    response_code=response["statusCode"]

    if(response_code and "data" in response):
        data_arr=response["data"]
        data_collection=data_arr["data"]
        array_size=len(data_collection)

        for i in range(array_size):
            current=data_collection[i]
            email=current["email"]
            login=current["login"]
            uuid=login["uuid"]
            login_username=login["username"]

            print(f"the email and some info are as follows {email} \n")
            print(f"the uuid is {uuid} username is {login_username}")
    else:
        raise Exception("Something went wrong")
    

def main():
    response=fetch_url(url)
    response=json_parse(response)
    data_processing(response)

if __name__=='__main__':
    main()