import pytest
import os
import allure

from basetools.my_logger import my_logger
from basetools.read_yaml import my_read_yaml
from main import obj_path

create_org_datas = my_read_yaml(os.path.join(obj_path,"casedata/maillistManage/creat_org.yaml"),key_word="create_org")

@allure.epic("通讯录管理")
@allure.feature("部门管理")
class TestOrg:
   @pytest.mark.parametrize("title,datas",create_org_datas)
   @allure.title("{title}")
   @allure.story("创建部门")
   def test_create_org(self, get_token,title,datas):
      # 获取token,前置已经获取，在my_api对象的token属性里面
      my_api = get_token
      # 准备测试数据
      method = datas.get("method")
      url = datas.get("url")
      data = datas.get("json_data")
      expect = datas.get("expect")
      # 请求接口
      my_logger.info("开始执行测试用例：{}".format(title))
      resp = my_api.my_request(method=method,
                        url=url,
                        # params={"access_token": my_api.token},
                        json=data
                        )
      # 断言响应
      assert expect == resp.json()["errcode"]


