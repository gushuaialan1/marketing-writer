#!/usr/bin/env python3
"""
LLM Client - Unified interface for different LLM providers
"""

import os
import json
import requests
from typing import Dict, List, Optional, Generator
from dataclasses import dataclass

@dataclass
class LLMConfig:
    provider: str  # 'openai', 'anthropic', 'kimi', 'custom'
    api_key: str
    base_url: str
    model: str
    temperature: float = 0.7
    max_tokens: int = 4096
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'LLMConfig':
        return cls(
            provider=data.get('provider', 'openai'),
            api_key=data.get('api_key', ''),
            base_url=data.get('base_url', ''),
            model=data.get('model', 'gpt-4'),
            temperature=data.get('temperature', 0.7),
            max_tokens=data.get('max_tokens', 4096)
        )
    
    def to_dict(self) -> Dict:
        return {
            'provider': self.provider,
            'api_key': self.api_key,
            'base_url': self.base_url,
            'model': self.model,
            'temperature': self.temperature,
            'max_tokens': self.max_tokens
        }

class LLMClient:
    """Unified LLM client supporting multiple providers"""
    
    def __init__(self, config: LLMConfig):
        self.config = config
        self.session = requests.Session()
        
    def chat(self, messages: List[Dict[str, str]], stream: bool = False) -> str:
        """Send chat completion request"""
        if self.config.provider == 'anthropic':
            return self._chat_anthropic(messages)
        else:
            # OpenAI-compatible API (includes Kimi)
            return self._chat_openai(messages, stream)
    
    def _chat_openai(self, messages: List[Dict[str, str]], stream: bool = False) -> str:
        """OpenAI-compatible API call"""
        headers = {
            'Authorization': f'Bearer {self.config.api_key}',
            'Content-Type': 'application/json'
        }
        
        # Kimi Code API requires User-Agent header
        if 'kimi.com' in self.config.base_url:
            headers['User-Agent'] = 'KimiCLI/0.77'
        
        payload = {
            'model': self.config.model,
            'messages': messages,
            'temperature': self.config.temperature,
            'max_tokens': self.config.max_tokens,
            'stream': stream
        }
        
        try:
            response = self.session.post(
                f"{self.config.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=300
            )
            response.raise_for_status()
            data = response.json()
            return data['choices'][0]['message']['content']
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"LLM API error: {e}")
        except (KeyError, IndexError) as e:
            raise RuntimeError(f"Invalid response format: {e}")
    
    def _chat_anthropic(self, messages: List[Dict[str, str]]) -> str:
        """Anthropic Claude API call"""
        headers = {
            'x-api-key': self.config.api_key,
            'Content-Type': 'application/json',
            'anthropic-version': '2023-06-01'
        }
        
        # Convert messages to Anthropic format
        system_msg = ""
        user_messages = []
        
        for msg in messages:
            if msg['role'] == 'system':
                system_msg = msg['content']
            else:
                user_messages.append({
                    'role': msg['role'],
                    'content': msg['content']
                })
        
        payload = {
            'model': self.config.model,
            'messages': user_messages,
            'max_tokens': self.config.max_tokens,
            'temperature': self.config.temperature
        }
        
        if system_msg:
            payload['system'] = system_msg
        
        try:
            response = self.session.post(
                f"{self.config.base_url}/messages",
                headers=headers,
                json=payload,
                timeout=300
            )
            response.raise_for_status()
            data = response.json()
            return data['content'][0]['text']
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Anthropic API error: {e}")
        except (KeyError, IndexError) as e:
            raise RuntimeError(f"Invalid response format: {e}")

class ConfigManager:
    """Manage global and per-campaign configuration"""
    
    CONFIG_FILE = '.marketing-writer-config.json'
    
    @classmethod
    def load_global(cls) -> Dict:
        """Load global configuration"""
        config_path = os.path.expanduser(f'~/{cls.CONFIG_FILE}')
        
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        
        return {}
    
    @classmethod
    def save_global(cls, config: Dict):
        """Save global configuration"""
        config_path = os.path.expanduser(f'~/{cls.CONFIG_FILE}')
        
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
    
    @classmethod
    def set_llm_config(cls, llm_config: LLMConfig):
        """Set global LLM configuration"""
        config = cls.load_global()
        config['llm'] = llm_config.to_dict()
        cls.save_global(config)
    
    @classmethod
    def get_llm_config(cls) -> Optional[LLMConfig]:
        """Get global LLM configuration"""
        config = cls.load_global()
        
        if 'llm' not in config:
            return None
        
        return LLMConfig.from_dict(config['llm'])
    
    @classmethod
    def interactive_setup(cls):
        """Interactive configuration setup"""
        print("🔧 Marketing Writer Configuration")
        print("=" * 50)
        
        print("\nSelect LLM provider:")
        print("1. OpenAI")
        print("2. Anthropic (Claude)")
        print("3. Kimi (Moonshot)")
        print("4. Custom OpenAI-compatible")
        
        choice = input("\nChoice (1-4): ").strip()
        
        providers = {
            '1': ('openai', 'https://api.openai.com/v1', 'gpt-4'),
            '2': ('anthropic', 'https://api.anthropic.com/v1', 'claude-3-sonnet-20240229'),
            '3': ('kimi', 'https://api.moonshot.cn/v1', 'moonshot-v1-8k'),
            '4': ('custom', None, None)
        }
        
        provider, default_url, default_model = providers.get(choice, ('openai', '', ''))
        
        if provider == 'custom':
            base_url = input("Base URL (e.g., https://api.example.com/v1): ").strip()
            model = input("Model name: ").strip()
        else:
            base_url = default_url
            model = default_model
        
        api_key = input(f"API Key for {provider}: ").strip()
        
        llm_config = LLMConfig(
            provider=provider,
            api_key=api_key,
            base_url=base_url,
            model=model
        )
        
        cls.set_llm_config(llm_config)
        print(f"\n✅ Configuration saved!")
        print(f"   Provider: {provider}")
        print(f"   Model: {model}")

# Default prompts for each agent
AGENT_PROMPTS = {
    'strategist': """你是一个专业的营销策略分析师。你的任务是通过分析产品信息，提取核心卖点并制定营销策略。

请分析以下产品，并提供：
1. 核心卖点（3-5个）
2. 目标受众画像
3. 核心情感锚点
4. 差异化定位
5. 关键信息点

输出格式为结构化的JSON或Markdown。

产品信息：
{product_info}
""",
    
    'planner': """你是一个营销文案结构设计师。你的任务是根据营销策略，设计文案的结构框架。

营销策略：
{strategy}

请设计：
1. 钩子方案（3个候选）
2. 整体结构（基于选定框架）
3. 每个段落的内容要点
4. 字数分配建议

框架类型：{framework}
""",
    
    'writer': """你是一个专业的营销文案撰稿人。你的任务是根据结构设计，撰写高质量的营销文案。

结构设计：
{structure}

请撰写文案，要求：
1. 语言口语化、有画面感
2. 情感真挚，不空洞
3. 卖点自然融入，不硬推
4. 钩子吸引人，CTA明确
5. 总字数控制在 {word_count} 字左右

请分段输出，每段标注段落类型（钩子/痛点/解决方案/产品/CTA）。
""",
    
    'editor': """你是一个资深的文案编辑。你的任务是优化营销文案，使其更具感染力。

原文案：
{draft}

请进行以下优化：
1. 替换陈词滥调，使用新鲜表达
2. 增强画面感和具体细节
3. 优化句子节奏，长短句交替
4. 调整语气，更贴近目标受众
5. 确保流畅度和可读性

请输出优化后的完整文案，并列出主要修改点。
""",
    
    'critic': """你是一个严格的营销文案审核员。请对以下文案进行8维度质量审核：

文案：
{content}

请从以下8个维度进行评分（1-10分），并给出具体建议：

1. 钩子强度 - 是否能在3秒内抓住注意力？
2. 痛点精准度 - 目标受众是否会产生共鸣？
3. 卖点清晰度 - 核心卖点是否明确？
4. 信任建立 - 是否有足够的背书和证据？
5. CTA明确度 - 行动号召是否清晰？
6. 合规安全性 - 是否有夸大或违规表述？
7. 节奏流畅度 - 阅读体验是否顺畅？
8. 情感曲线 - 是否有起伏变化？

输出JSON格式：
{{
  "overall_score": 8.2,
  "passed": true/false,
  "dimensions": [
    {{"name": "钩子强度", "score": 8, "passed": true, "comment": "..."}}
  ],
  "issues": ["..."],
  "suggestions": ["..."]
}}
"""
}

if __name__ == '__main__':
    # Test configuration
    ConfigManager.interactive_setup()
