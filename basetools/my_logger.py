import logging
import time
import os

class _MyLogger:

    def __init__(self):
        #定义日志记录器
        self.logger = logging.getLogger()
        #定义记录器的日志级别
        self.logger.setLevel(logging.DEBUG)

        #定义控制台输出的处理器
        sh = logging.StreamHandler()
        #设置处理器的日志级别
        sh.setLevel(logging.INFO)

        #文件路径处理
        file_name = "{}.log".format(time.strftime("%Y-%m-%d"))
        cmd_path = str(os.path.dirname(__file__))
        cmd_path = os.path.join(cmd_path,"..","log")
        if not os.path.isdir(cmd_path):
            os.makedirs(cmd_path)

        #定义文本输出的处理器
        fh = logging.FileHandler(os.path.join(cmd_path,file_name),encoding='utf-8')
        #设置文本日志等级
        fh.setLevel(logging.INFO)
        #定义日志输出格式
        formatter = logging.Formatter('%(asctime)s|%(levelname)s|%(filename)s|%(lineno)s|%(message)s')
        #设置处理器的日志格式
        sh.setFormatter(formatter)
        fh.setFormatter(formatter)
        #将处理器添加到记录器
        self.logger.addHandler(sh)
        self.logger.addHandler(fh)

my_logger = _MyLogger().logger