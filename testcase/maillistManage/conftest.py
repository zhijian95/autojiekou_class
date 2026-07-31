import pytest

from baseAPI.base_api import BaseAPI
from config import *

@pytest.fixture(scope="session")
def get_token():
   #实例化一个接口
   my_api = BaseAPI()
   #调用封装好的接口，获取token，token存储到对象my_api的token属性上
   my_api.my_get_token(url=token_url,corpid=corpid,corpsecret=corpsecret)
   return my_api