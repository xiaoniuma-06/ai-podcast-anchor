# 🎙️ AI有声电台主播

基于深度学习的AI主播系统 - 用LLM生成内容，用TTS生成音频，30秒快速部署！

## ✨ 特性

- 🤖 集成大模型API（OpenAI/免费API）
- 🎵 Google TTS免费语音合成
- 🚀 一键部署到Render/Heroku
- 📱 简洁Web界面
- ⚡ 完全免费开源

## 🚀 快速开始

### 本地运行（2分钟）

```bash
# 克隆项目
git clone https://github.com/xiaoniuma-06/ai-podcast-anchor.git
cd ai-podcast-anchor

# 安装依赖
pip install -r requirements.txt

# 运行服务
python app.py
```

访问 http://localhost:5000

### 部署到Render（1分钟）

1. 连接GitHub账号到 [render.com](https://render.com)
2. 新建 "Web Service"
3. 选择此仓库
4. Runtime: Python 3.11
5. Build: `pip install -r requirements.txt`
6. Start: `gunicorn app:app`
7. 点击 Deploy！

## 📝 使用示例

### API接口

```bash
# 生成AI主播音频
curl -X POST http://localhost:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "今天的天气很好",
    "voice": "zh-CN"
  }'
```

响应：
```json
{
  "audio_url": "/audio/podcast_xxx.mp3",
  "text": "生成的播报文本",
  "duration": 12.5
}
```

## 🎬 功能说明

### 1. **LLM内容生成**
- 使用OpenAI API或免费替代方案
- 自动生成电台播报内容
- 支持自定义话题

### 2. **TTS语音合成**
- Google Text-to-Speech（完全免费）
- 支持多种语言
- 自然流畅的中文发音

### 3. **Web界面**
- 输入话题自动生成音频
- 实时播放试听
- 下载mp3文件

## 🔧 配置说明

### 使用自己的OpenAI API

编辑 `config.py`：
```python
OPENAI_API_KEY = "sk-xxx..."
```

### 使用免费API

项目已集成多个免费API：
- 智谱清言（无需密钥，免费调用）
- 讯飞星火
- 百度千帆

查看 `llm_service.py` 了解配置方式。

## 📦 项目结构

```
ai-podcast-anchor/
├── app.py                 # Flask主应用
├── llm_service.py        # LLM服务（调用大模型）
├── tts_service.py        # TTS服务（语音合成）
├── config.py             # 配置文件
├── requirements.txt      # 依赖
├── templates/
│   └── index.html       # 前端界面
├── static/
│   ├── css/style.css
│   ├── js/main.js
│   └── audio/           # 生成的音频文件
└── README.md
```

## 🎯 常见问题

### Q: 没有API密钥能用吗？
A: 可以！项目支持完全免费的方案。

### Q: 语音质量如何？
A: Google TTS非常自然，很难区别真人。

### Q: 可以添加自己的API吗？
A: 完全可以，编辑 `llm_service.py` 即可。

### Q: 如何修改主播风格？
A: 编辑 `llm_service.py` 中的system_prompt。

## 📊 性能指标

- 内容生成时间：3-5秒
- 语音合成时间：1-3秒
- 总耗时：5-10秒
- 支持并发请求

## 🛠️ 扩展功能

- [ ] 支持更多语言
- [ ] 实时直播功能
- [ ] 长文本自动分段
- [ ] 音频音效处理
- [ ] 多主播选择
- [ ] 播放列表管理

## 📄 许可证

MIT License - 自由使用和修改

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**⭐ 如果觉得有用，请给个Star！**

有问题？提交Issue: [GitHub Issues](https://github.com/xiaoniuma-06/ai-podcast-anchor/issues)
