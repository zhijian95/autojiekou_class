import pytest
import os

from basetools.my_logger import my_logger

obj_path = os.path.dirname(__file__)

if __name__ == "__main__":
    my_logger.info("开始执行接口自动化用例".center(50,"*"))
    pytest.main()
    my_logger.info("接口自动化用例执行完毕".center(50, "*"))
    my_logger.info("开始生成html测试报告".center(50, "*"))
    os.system("allure  generate ./report/json_report/ -o ./report/html_report --clean")
