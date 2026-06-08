import os
from dotenv import load_dotenv

load_dotenv()

# API配置
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# 使用免费API（推荐）
USE_FREE_API = os.getenv("USE_FREE_API", "true").lower() == "true"

# TTS配置
TTS_LANG = "zh-CN"  # 中文
TTS_SLOW = False  # 正常速度

# Flask配置
FLASK_ENV = os.getenv("FLASK_ENV", "production")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"

# 文件存储
AUDIO_FOLDER = "static/audio"
MAX_AUDIO_FILES = 100  # 最多保留100个音频文件

# LLM配置
LLM_MODEL = "gpt-3.5-turbo"
LLM_TEMPERATURE = 0.7
LLM_MAX_TOKENS = 500
