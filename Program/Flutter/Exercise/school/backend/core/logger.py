import os
import logging
from config import root_path
from logging.handlers import TimedRotatingFileHandler
import time
# Disable uvicorn access logger
uvicorn_access = logging.getLogger("uvicorn.access")
uvicorn_access.disabled = True

logFileFormatter = logging.Formatter(
    # fmt=f"%(levelname)s %(asctime)s (%(relativeCreated)d) \t %(pathname)s F%(funcName)s L%(lineno)s - %(message)s",
    # fmt=f"%(levelname)s %(asctime)s (%(relativeCreated)d) \t F%(funcName)s L%(lineno)s - %(message)s",
    fmt=f"%(levelname)s %(asctime)s (%(relativeCreated)d) \t %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log_dir = os.path.join(root_path, "log")
if not os.path.exists(log_dir):
    os.makedirs(log_dir)

log_file_path = os.path.join(log_dir, time.strftime('%Y%m%d%H') + '.log')
fileHandler = logging.FileHandler(filename=log_file_path)
fileHandler = logging.FileHandler(filename=str(root_path)+'/log/'+time.strftime('%Y%m%d%H')+'.log')
eodFileHandler = logging.FileHandler(filename=str(root_path)+'/log/eod_'+time.strftime('%Y%m%d')+'.log')
# fileHandler = TimedRotatingFileHandler(
#     str(root_path)+'/log/api.log',
#     when="D",
#     backupCount=10,
#     encoding="utf-8",
# )
fileHandler.setFormatter(logFileFormatter)
# fileHandler.setLevel(level=logging.INFO)
fileHandler.setLevel(level=logging.DEBUG)

logger = logging.getLogger("uvicorn")
logger.addHandler(fileHandler)
logger.setLevel(logging.getLevelName(logging.DEBUG))

eodLogger = logging.getLogger("eod")
eodLogger.addHandler(eodFileHandler)
eodLogger.setLevel(logging.getLevelName(logging.DEBUG))