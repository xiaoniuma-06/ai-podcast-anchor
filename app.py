from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from llm_service import LLMService
from tts_service import TTSService
import os
from datetime import datetime
from config import DEBUG, AUDIO_FOLDER

app = Flask(__name__)
CORS(app)

# 确保audio文件夹存在
if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)


@app.route("/")
def index():
    """主页面"""
    return render_template("index.html")


@app.route("/api/generate", methods=["POST"])
def generate_podcast():
    """
    生成AI主播播报音频

    请求体:
    {
        "topic": "播报话题",
        "style": "professional|casual|funny",
        "voice": "zh-CN"
    }

    返回:
    {
        "success": true,
        "audio_url": "/static/audio/podcast_xxx.mp3",
        "text": "生成的文本",
        "duration": 12.5,
        "timestamp": "2024-01-01T12:00:00"
    }
    """
    try:
        data = request.get_json()
        topic = data.get("topic", "今天的新闻")
        style = data.get("style", "professional")

        if not topic or len(topic.strip()) == 0:
            return jsonify({"success": False, "error": "话题不能为空"}), 400

        print(f"[请求] 生成播报: topic={topic}, style={style}")

        # 1. 用LLM生成播报文本
        print("[步骤1] 生成播报文本...")
        podcast_text = LLMService.generate_podcast_content(topic, style)
        print(f"[生成文本] {len(podcast_text)} 字")

        # 2. 用TTS转换为语音
        print("[步骤2] 转换为语音...")
        audio_path = TTSService.text_to_speech(podcast_text)
        print(f"[音频文件] {audio_path}")

        # 3. 计算时长（估算）
        duration = len(podcast_text) * 0.25  # 粗略估计

        return jsonify(
            {
                "success": True,
                "audio_url": audio_path,
                "text": podcast_text,
                "duration": round(duration, 1),
                "timestamp": datetime.now().isoformat(),
            }
        )

    except Exception as e:
        print(f"[错误] {str(e)}")
        return (
            jsonify({"success": False, "error": str(e)}),
            500,
        )


@app.route("/api/health", methods=["GET"])
def health():
    """健康检查"""
    return jsonify({"status": "ok", "timestamp": datetime.now().isoformat()})


@app.route("/api/styles", methods=["GET"])
def get_styles():
    """获取可用的播报风格"""
    return jsonify(
        {
            "styles": [
                {"value": "professional", "label": "专业播报"},
                {"value": "casual", "label": "轻松随意"},
                {"value": "funny", "label": "幽默搞笑"},
            ]
        }
    )


@app.route("/static/audio/<filename>", methods=["GET"])
def serve_audio(filename):
    """提供音频文件下载"""
    try:
        return send_file(
            os.path.join(AUDIO_FOLDER, filename),
            mimetype="audio/mpeg",
            as_attachment=True,
            download_name=filename,
        )
    except FileNotFoundError:
        return jsonify({"error": "文件未找到"}), 404


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "未找到"}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "服务器错误"}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=DEBUG)
