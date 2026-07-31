import yaml
from basetools.my_logger import my_logger


def my_read_yaml(file_name,key_word=None):
    my_logger.info("读取测试数据，文件为{}".format(file_name))
    with open(file_name,"r",encoding="utf-8") as f:
        yaml_datas = yaml.safe_load(f)
    if key_word:
        new_yaml_datas = []
        for data in yaml_datas:
            if data.get("key_word") == key_word:
                new_yaml_datas.append(data)
        yaml_data = [(next(iter(yaml_data.values())),yaml_data) for yaml_data in new_yaml_datas]
        return yaml_data
    else:
        yaml_data = [(next(iter(yaml_data.values())),yaml_data) for yaml_data in yaml_datas]
        return yaml_data
