import logging
import logging.config

# 配置文件
logging.config.fileConfig('../../微信聊天记录/xwechat_files/wxid_x9gz11lsob4e22_ab66/msg/file/2026-05/logging.conf')

rootLoger = logging.getLogger()
rootLoger.debug('这是调用配置文件中的root')

logger = logging.getLogger('applog')
logger.debug('这是调用配置文件中的applog')

abc = logging.getLogger('abc')
abc.debug('abc')