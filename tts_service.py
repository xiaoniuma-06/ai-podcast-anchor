from gtts import gTTS
import os
from datetime import datetime
from config import AUDIO_FOLDER, TTS_LANG, TTS_SLOW, MAX_AUDIO_FILES


class TTSService:
    """文本转语音服务 - 使用Google TTS"""

    @staticmethod
    def text_to_speech(text: str, filename: str = None) -> str:
        """
        将文本转换为语音MP3文件

        Args:
            text: 要转换的文本
            filename: 输出文件名（可选）

        Returns:
            文件相对路径
        """
        try:
            # 创建audio文件夹
            if not os.path.exists(AUDIO_FOLDER):
                os.makedirs(AUDIO_FOLDER)

            # 生成文件名
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:17]
                filename = f"podcast_{timestamp}.mp3"

            filepath = os.path.join(AUDIO_FOLDER, filename)

            # 使用gTTS生成语音
            print(f"[TTS] 正在合成语音...")
            tts = gTTS(text=text, lang=TTS_LANG, slow=TTS_SLOW)
            tts.save(filepath)

            print(f"[TTS] 语音合成完成: {filepath}")

            # 清理过期文件
            TTSService._cleanup_old_files()

            # 返回相对路径
            return f"/{filepath}"

        except Exception as e:
            print(f"[TTS] 语音合成失败: {e}")
            raise

    @staticmethod
    def _cleanup_old_files():
        """清理过期的音频文件"""
        try:
            files = os.listdir(AUDIO_FOLDER)
            if len(files) > MAX_AUDIO_FILES:
                # 按修改时间排序，删除最旧的文件
                files_with_time = [
                    (f, os.path.getmtime(os.path.join(AUDIO_FOLDER, f)))
                    for f in files
                    if f.endswith(".mp3")
                ]
                files_with_time.sort(key=lambda x: x[1])

                # 删除最旧的文件
                for filename, _ in files_with_time[: len(files_with_time) - MAX_AUDIO_FILES]:
                    os.remove(os.path.join(AUDIO_FOLDER, filename))
                    print(f"[清理] 删除旧文件: {filename}")
        except Exception as e:
            print(f"[清理] 文件清理失败: {e}")


# 使用示例
if __name__ == "__main__":
    service = TTSService()
    audio_path = service.text_to_speech("大家好，这是一个测试播报。")
    print(f"生成的音频文件: {audio_path}")
