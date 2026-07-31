import requests
from basetools.my_logger import my_logger

class BaseAPI:
    def __init__(self):
        self.token = None

    def my_request(self,method,url,**kwargs):
        """
        wework接口请求封装
        :param method:
        :param url:
        :param json:
        :param params:
        :return:
        """
        my_logger.info(f"开始请求接口：{url},请求方式:{method},请求参数:{kwargs}")
        try:
            #判断token是否存在，存在则直接封装使用
            if self.token:
                self.response = requests.request(method=method, url=url,params={"access_token":self.token}, **kwargs)
                my_logger.info("接口请求成功，响应信息为{}".format(self.response.text))
                return self.response
            else:
                self.response = requests.request(method=method, url=url, **kwargs)
                my_logger.info("接口请求成功，响应信息为{}".format(self.response.text))
                return self.response
        except:
            my_logger.warning("接口请求失败，请检查请求信息！")
            raise

    def my_get_token(self,url,corpid,corpsecret):

        params = {
            "corpid":corpid,
            "corpsecret":corpsecret
        }

        my_logger.info("开始请求接口，获取token")
        resp = self.my_request(method="get",url=url,params=params)
        try:
            self.token = resp.json()["access_token"]
            my_logger.info("获取token成功，token值为{}".format(self.token))
        except:
            my_logger.warning("token获取失败，请检查错误信息{}".format(resp.text))
            raise


