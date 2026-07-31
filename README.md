# 企业微信接口自动化测试框架

基于 **Pytest + Requests + Allure + YAML** 的企业微信通讯录管理接口自动化测试项目。

## 项目结构

```
autojiekou_class/
├── main.py                              # 项目入口，执行测试并生成 Allure 报告
├── config.py                            # 全局配置（企业ID、凭证密钥、接口URL）
├── pytest.ini                           # Pytest 配置文件
├── baseAPI/
│   └── base_api.py                      # 接口请求封装（Token 管理、统一请求）
├── basetools/
│   ├── my_logger.py                     # 日志工具（控制台 + 文件双输出，按天切割）
│   └── read_yaml.py                     # YAML 测试数据读取（支持 key_word 筛选）
├── casedata/
│   └── maillistManage/
│       └── creat_org.yaml               # 部门管理测试数据（创建/编辑部门）
├── testcase/
│   └── maillistManage/
│       ├── conftest.py                  # 公共 fixture（session 级别 Token 获取）
│       └── test_orgManage.py            # 部门管理测试用例（数据驱动）
├── log/                                 # 日志输出目录（按日期命名）
└── report/                              # Allure 测试报告目录
```

## 环境依赖

- Python 3.14+
- 依赖包：

| 包名 | 用途 |
|------|------|
| pytest | 测试框架 |
| requests | HTTP 接口请求 |
| pyyaml | 读取 YAML 测试数据 |
| allure-pytest | 生成 HTML 测试报告 |

### 安装依赖

```bash
pip install pytest requests pyyaml allure-pytest
```

## 快速开始

### 1. 配置企业微信参数

编辑 `config.py`，替换为你自己的企业微信应用参数：

```python
token_url = "https://qyapi.weixin.qq.com/cgi-bin/gettoken"
corpid = "你的企业ID"
corpsecret = "你的应用凭证密钥"
```

### 2. 运行测试

```bash
# 运行全部测试用例
python main.py

# 或者直接使用 pytest
pytest
```

### 3. 查看报告

```bash
# 生成并打开 Allure HTML 报告
allure serve ./report/json_report
```

## 核心模块说明

### baseAPI/base_api.py — 接口请求封装

| 方法 | 说明 |
|------|------|
| `my_request(method, url, **kwargs)` | 统一接口请求，自动注入 token，返回 `Response` 对象 |
| `my_get_token(url, corpid, corpsecret)` | 获取企业微信 access_token，存储到 `self.token` |

### basetools/read_yaml.py — 测试数据读取

```python
# 读取全部数据
my_read_yaml("casedata/xxx.yaml")

# 按 key_word 筛选数据
my_read_yaml("casedata/xxx.yaml", key_word="create_org")
```

### YAML 测试数据格式

```yaml
- title: 正常场景-常规中文部门名称
  key_word: create_org          # 用于筛选用例的关键字
  method: post                   # HTTP 请求方式
  url: https://qyapi.weixin.qq.com/cgi-bin/department/create
  json_data:                     # 请求体
    name: 研发部
    parentid: 1
  expect: 60008                  # 预期 errcode
```

### conftest.py — 公共 Fixture

`get_token` fixture 定义在 `testcase/maillistManage/conftest.py` 中，作用域为 `session`，整个测试过程只获取一次 token，所有用例复用：

```python
@pytest.fixture(scope="session")
def get_token():
    my_api = BaseAPI()
    my_api.my_get_token(url=token_url, corpid=corpid, corpsecret=corpsecret)
    return my_api
```

### 日志系统

- **控制台输出**：INFO 级别，实时查看执行过程
- **文件输出**：`log/YYYY-MM-DD.log`，UTF-8 编码，按天归档
- 日志格式：`时间|级别|文件名|行号|消息`

## 编写测试用例

1. 在 `casedata/` 下创建 YAML 数据文件
2. 在 `testcase/` 下编写测试脚本，使用 `my_read_yaml()` 加载数据
3. 使用 `@pytest.mark.parametrize` 实现数据驱动
4. 添加 `@allure.title()`、`@allure.epic()` 等标记生成可视化报告

```python
import allure
import pytest
from basetools.read_yaml import my_read_yaml

datas = my_read_yaml("casedata/xxx.yaml", key_word="xxx")

@allure.epic("通讯录管理")
@allure.feature("部门管理")
class TestOrg:
    @pytest.mark.parametrize("title,datas", datas)
    @allure.title("{title}")
    def test_xxx(self, get_token, title, datas):
        my_api = get_token
        resp = my_api.my_request(
            method=datas["method"],
            url=datas["url"],
            json=datas["json_data"]
        )
        assert datas["expect"] == resp.json()["errcode"]
```

## Pytest 配置

`pytest.ini` 中已配置：

- 测试路径：`testcase`
- Allure 报告输出：`./report/json_report`
- 默认启用 `-s` 实时输出日志
