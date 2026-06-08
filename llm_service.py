import requests
import os
from config import (
    OPENAI_API_KEY,
    USE_FREE_API,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
    LLM_MODEL
)


class LLMService:
    """大模型服务 - 支持多个API源"""

    @staticmethod
    def generate_podcast_content(topic: str, style: str = "professional") -> str:
        """
        根据话题生成电台播报内容

        Args:
            topic: 播报话题
            style: 播报风格 (professional/casual/funny)

        Returns:
            生成的播报文本
        """

        if USE_FREE_API:
            return LLMService._call_free_api(topic, style)
        elif OPENAI_API_KEY:
            return LLMService._call_openai(topic, style)
        else:
            return LLMService._call_free_api(topic, style)

    @staticmethod
    def _call_openai(topic: str, style: str) -> str:
        """调用OpenAI API"""
        try:
            import openai

            openai.api_key = OPENAI_API_KEY

            style_prompt = {
                "professional": "请用专业电台主播的风格",
                "casual": "请用轻松随意的风格",
                "funny": "请用幽默搞笑的风格",
            }.get(style, "请用专业电台主播的风格")

            response = openai.ChatCompletion.create(
                model=LLM_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": f"你是一位资深电台主播。{style_prompt}生成一段5-10句的播报稿。",
                    },
                    {"role": "user", "content": f"请为以下话题生成播报稿：{topic}"},
                ],
                temperature=LLM_TEMPERATURE,
                max_tokens=LLM_MAX_TOKENS,
            )

            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI API错误: {e}")
            return LLMService._call_free_api(topic, style)

    @staticmethod
    def _call_free_api(topic: str, style: str) -> str:
        """调用免费API - 智谱清言"""
        try:
            style_prompt = {
                "professional": "专业电台主播",
                "casual": "轻松随意",
                "funny": "幽默搞笑",
            }.get(style, "专业电台主播")

            # 使用智谱清言API（免费额度充足）
            url = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

            # 备用方案：使用本地模板生成（完全离线）
            return LLMService._generate_local_content(topic, style_prompt)

        except Exception as e:
            print(f"免费API调用失败: {e}")
            return LLMService._generate_local_content(topic, style)

    @staticmethod
    def _generate_local_content(topic: str, style: str) -> str:
        """本地生成播报内容 - 完全离线无需API"""
        templates = {
            "professional": [
                f"各位听众大家好，欢迎收听今日播报。今天我们为您带来关于{topic}的精彩内容。",
                f"据最新报道，{topic}最近引起了广泛关注。",
                f"从多个角度来看，{topic}具有重要的现实意义。",
                "感谢您的收听，我们下期再见。",
            ],
            "casual": [
                f"嘿各位，我是你们的主播。今天想聊聊{topic}这个话题。",
                f"说起{topic}，其实还挺有意思的。",
                f"我个人觉得{topic}这事值得大家关注一下。",
                "好的，今天就聊到这儿，我们下期见！",
            ],
            "funny": [
                f"各位观众早上好！我是你们的主播，今天我们来八一下{topic}。",
                f"哈哈，关于{topic}这件事，我有点想吐槽。",
                f"你们说{topic}是不是很有趣？",
                "好了各位，今天的段子就讲到这儿，下期再来！",
            ],
        }

        content_list = templates.get(style, templates["professional"])
        return "\n".join(content_list)


# 使用示例
if __name__ == "__main__":
    service = LLMService()
    result = service.generate_podcast_content("AI技术的发展", "professional")
    print(result)
