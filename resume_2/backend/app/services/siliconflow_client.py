import json
import os
import random
from typing import Any, Dict, List, Optional

import requests


def _config_path_default() -> str:
    # backend/app/services/siliconflow_client.py -> backend/config/siliconflow.json
    return os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "config", "siliconflow.json"
    )


def _load_siliconflow_config() -> Dict[str, Any]:
    """
    课程演示用：把硅基流动相关信息集中放到一个 JSON 文件里。

    优先级：
    1) 环境变量（SILICONFLOW_API_KEY / SILICONFLOW_BASE_URL / SILICONFLOW_MODEL）
    2) 配置文件（backend/config/siliconflow.json）
    """
    cfg_path = os.getenv("SILICONFLOW_CONFIG_PATH", "").strip() or _config_path_default()
    try:
        with open(cfg_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
    except FileNotFoundError:
        return {}
    except Exception:
        return {}
    return {}


# 模拟数据 - 用于演示模式
_MOCK_SECTIONS_RESPONSE = {
    "sections": [
        {
            "name": "基本信息",
            "content": "张三 | 138-0000-0000 | zhangsan@example.com | 求职意向：软件工程师 | 毕业院校：某大学计算机科学与技术专业"
        },
        {
            "name": "教育背景",
            "content": "2020年9月 - 2024年6月 某大学 计算机科学与技术专业 本科\n主修课程：数据结构、算法设计、操作系统、计算机网络、数据库原理"
        },
        {
            "name": "实习经历",
            "content": "2023年6月 - 2023年9月 某科技公司 软件工程师实习生\n负责后端接口开发，参与项目需求分析和技术方案设计"
        },
        {
            "name": "项目经历",
            "content": "学生管理系统开发项目\n技术栈：Java Spring Boot + MySQL\n负责用户模块和权限管理功能开发"
        },
        {
            "name": "技能栈/技术能力",
            "content": "编程语言：Java、Python、JavaScript\n框架：Spring Boot、Vue.js\n数据库：MySQL、Redis\n工具：Git、Docker、Jenkins"
        },
        {
            "name": "证书/获奖",
            "content": "计算机二级证书\n英语四级证书\n校级奖学金"
        },
        {
            "name": "自我评价",
            "content": "积极主动，学习能力强，具有良好的团队合作精神。对新技术有浓厚兴趣，乐于接受挑战。"
        }
    ],
    "notes": "简历内容完整，模块清晰"
}

_MOCK_SUGGESTIONS_RESPONSE = {
    "overall_summary": "整体简历结构清晰，内容充实。建议突出量化成果，增强专业技能描述，优化项目经历表述方式。",
    "items": [
        {
            "name": "基本信息",
            "issues": ["缺少个人亮点或核心竞争力描述", "求职意向不够具体"],
            "recommendations": ["添加1-2句个人核心优势", "明确具体的职位方向和期望"],
            "rewrite_example": "张三 | 138-0000-0000 | zhangsan@example.com\n求职意向：后端开发工程师（Java方向）\n3年开发经验 | 全栈能力 | 热爱技术"
        },
        {
            "name": "教育背景",
            "issues": ["课程罗列过于简单", "缺乏成绩或排名说明"],
            "recommendations": ["突出核心专业课成绩", "如有排名可注明"],
            "rewrite_example": "2020年9月 - 2024年6月 某大学 计算机科学与技术专业 本科\nGPA: 3.8/4.0 | 专业排名前10%\n主修：数据结构(A+)、算法设计(A+)、操作系统(A)"
        },
        {
            "name": "实习经历",
            "issues": ["职责描述泛泛而谈", "缺少量化成果"],
            "recommendations": ["用行动动词开头", "量化工作成果"],
            "rewrite_example": "2023年6月 - 2023年9月 某科技公司 软件工程师实习生\n- 参与3个后端接口模块开发，代码覆盖率达85%\n- 优化数据库查询，接口响应时间降低30%\n- 协助完成需求分析文档5篇"
        },
        {
            "name": "项目经历",
            "issues": ["项目描述过于简单", "缺少技术难点和解决方法"],
            "recommendations": ["STAR法则描述项目", "突出技术亮点"],
            "rewrite_example": "学生管理系统 | 后端开发 | Java Spring Boot + MySQL\n- 负责用户认证模块设计与实现\n- 解决高并发场景下的缓存一致性问题\n- 独立完成需求分析、技术选型和代码开发"
        },
        {
            "name": "技能栈/技术能力",
            "issues": ["技能描述过于宽泛", "缺少熟练度说明"],
            "recommendations": ["按类别分组展示", "标注技能熟练度"],
            "rewrite_example": "后端技术：Java(熟练)、Spring Boot(熟练)、MySQL(熟练)\n前端技术：Vue.js(良好)、JavaScript(熟练)\n工具：Git、Docker、Jenkins、Redis"
        },
        {
            "name": "证书/获奖",
            "issues": ["证书含金量较低", "缺少技术类认证"],
            "recommendations": ["突出技术相关证书", "如有竞赛奖项可补充"],
            "rewrite_example": "技术证书：计算机二级、英语四级\n荣誉奖项：校级一等奖学金(2次)、程序设计竞赛三等奖"
        },
        {
            "name": "自我评价",
            "issues": ["内容过于空泛", "缺少独特性"],
            "recommendations": ["结合具体经历", "突出差异化优势"],
            "rewrite_example": "热爱技术，持续学习。有良好的问题分析和解决能力，善于沟通协作。对分布式系统和微服务架构有浓厚兴趣，期望在技术道路上不断成长。"
        }
    ]
}


class SiliconFlowClient:
    """
    适配“类 OpenAI chat/completions”风格接口。
    你在课程中可以替换为你实际使用的硅基流动模型/端点。
    
    支持模拟模式：设置环境变量 SILICONFLOW_MOCK=true 可启用本地模拟数据
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model: Optional[str] = None,
    ) -> None:
        self._use_mock = os.getenv("SILICONFLOW_MOCK", "").strip().lower() == "true"
        
        if not self._use_mock:
            cfg = _load_siliconflow_config()

            env_api_key = os.getenv("SILICONFLOW_API_KEY", "").strip()
            env_base_url = os.getenv("SILICONFLOW_BASE_URL", "").strip()
            env_model = os.getenv("SILICONFLOW_MODEL", "").strip()

            self.api_key = (api_key or env_api_key or cfg.get("apiKey") or cfg.get("api_key") or "").strip()
            self.base_url = (
                base_url
                or env_base_url
                or cfg.get("baseUrl")
                or cfg.get("base_url")
                or "https://api.siliconflow.cn/v1"
            ).strip()
            self.model = (model or env_model or cfg.get("model") or cfg.get("modelName") or "").strip() or "Qwen2.5-72B-Instruct"

            if not self.api_key:
                raise RuntimeError(
                    "SILICONFLOW API Key 未设置：请配置环境变量或填写 backend/config/siliconflow.json"
                )

    def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.2,
        max_tokens: int = 2048,
        extra: Optional[Dict[str, Any]] = None,
    ) -> str:
        # 模拟模式：返回预设数据
        if self._use_mock:
            user_content = messages[-1]["content"] if messages else ""
            # 先判断是否是建议生成请求（优先级更高）
            if "建议" in user_content or "优化" in user_content or "recommendations" in user_content:
                return json.dumps(_MOCK_SUGGESTIONS_RESPONSE, ensure_ascii=False)
            elif "模块" in user_content or "sections" in user_content or "结构化" in user_content:
                return json.dumps(_MOCK_SECTIONS_RESPONSE, ensure_ascii=False)
            else:
                return json.dumps({"result": "模拟模式响应"}, ensure_ascii=False)
        
        # 真实模式：调用硅基流动 API
        url = self.base_url.rstrip("/") + "/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload: Dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if extra:
            payload.update(extra)

        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=120)
        except requests.RequestException as e:
            raise RuntimeError(f"硅基流动请求异常: {e}") from e

        # 让课程里更容易定位问题：把硅基流动返回的 body 透传出来
        if not resp.ok:
            resp_text = ""
            try:
                resp_text = (resp.text or "").strip()
            except Exception:
                resp_text = ""
            resp_text = resp_text[:5000]  # 避免把超长内容塞爆前端/日志
            raise RuntimeError(
                f"硅基流动返回错误: HTTP {resp.status_code} {resp.reason}; "
                f"body={resp_text or '(空响应)'}; model={self.model}"
            )

        data = resp.json()

        # OpenAI 风格
        try:
            return data["choices"][0]["message"]["content"]
        except Exception:
            # 尝试从其它字段中兜底
            for k in ["output_text", "text", "result"]:
                if k in data and isinstance(data[k], str):
                    return data[k]
            raise RuntimeError(f"无法解析硅基流动响应: {data}")


def extract_json_object(text: str) -> Any:
    """
    模型偶尔会在 JSON 前后夹杂解释，这个函数会尽量“拎出”第一段 JSON 对象。
    """
    text = text.strip()
    first = text.find("{")
    last = text.rfind("}")
    if first == -1 or last == -1 or last <= first:
        raise ValueError("未找到可解析的 JSON 对象片段")
    return json.loads(text[first : last + 1])

