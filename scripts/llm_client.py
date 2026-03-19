#!/usr/bin/env python3
"""
LLM Client - Unified interface with dual mode support

Modes:
1. Standalone: Direct API calls (requires key)
2. Skill Mode: Returns prompts for host AI to execute (no key needed)
"""

import os
import json
import requests
from typing import Dict, List, Optional, Union, Generator
from dataclasses import dataclass, asdict

@dataclass
class LLMConfig:
    provider: str = 'openai'
    api_key: str = ''
    base_url: str = 'https://api.openai.com/v1'
    model: str = 'gpt-4'
    temperature: float = 0.7
    max_tokens: int = 4096
    skill_mode: bool = False  # New: skill mode toggle
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'LLMConfig':
        return cls(
            provider=data.get('provider', 'openai'),
            api_key=data.get('api_key', ''),
            base_url=data.get('base_url', ''),
            model=data.get('model', 'gpt-4'),
            temperature=data.get('temperature', 0.7),
            max_tokens=data.get('max_tokens', 4096),
            skill_mode=data.get('skill_mode', False)
        )
    
    def to_dict(self) -> Dict:
        return asdict(self)

class SkillModeResponse:
    """Response wrapper for skill mode"""
    def __init__(self, prompt: str, system_prompt: str, metadata: Dict):
        self.prompt = prompt
        self.system_prompt = system_prompt
        self.metadata = metadata
        self.is_skill_mode = True
    
    def to_dict(self) -> Dict:
        return {
            'mode': 'skill',
            'system_prompt': self.system_prompt,
            'prompt': self.prompt,
            'metadata': self.metadata
        }
    
    def __str__(self) -> str:
        """Return formatted prompt for display"""
        return f"""# Skill Mode - Prompt Ready

## System Prompt
{self.system_prompt}

## User Prompt
{self.prompt}

## Metadata
- Stage: {self.metadata.get('stage', 'unknown')}
- Product: {self.metadata.get('product', 'unknown')}
- Instructions: Copy the User Prompt above and execute with your LLM.
"""

class LLMClient:
    """Unified LLM client supporting standalone and skill modes"""
    
    def __init__(self, config: LLMConfig):
        self.config = config
        self.session = requests.Session()
        
    def chat(self, messages: List[Dict[str, str]], 
             stream: bool = False,
             skill_metadata: Optional[Dict] = None) -> Union[str, SkillModeResponse]:
        """
        Send chat completion request or return prompt for skill mode
        
        Args:
            messages: List of message dicts with 'role' and 'content'
            stream: Whether to stream response
            skill_metadata: Additional metadata for skill mode
            
        Returns:
            str: LLM response in standalone mode
            SkillModeResponse: Prompt wrapper in skill mode
        """
        if self.config.skill_mode:
            # Skill mode: return prompt for host AI
            return self._prepare_skill_prompt(messages, skill_metadata)
        else:
            # Standalone mode: call API directly
            if self.config.provider == 'anthropic':
                return self._chat_anthropic(messages)
            else:
                return self._chat_openai(messages, stream)
    
    def _prepare_skill_prompt(self, messages: List[Dict[str, str]], 
                              metadata: Optional[Dict]) -> SkillModeResponse:
        """Prepare prompt for skill mode"""
        system_prompt = ""
        user_prompt = ""
        
        for msg in messages:
            if msg['role'] == 'system':
                system_prompt = msg['content']
            elif msg['role'] == 'user':
                user_prompt = msg['content']
        
        return SkillModeResponse(
            prompt=user_prompt,
            system_prompt=system_prompt,
            metadata=metadata or {}
        )
    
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
            # Check if running in skill mode (Cursor or other AI IDE)
            if cls._detect_skill_mode():
                return LLMConfig(skill_mode=True)
            return None
        
        return LLMConfig.from_dict(config['llm'])
    
    @classmethod
    def _detect_skill_mode(cls) -> bool:
        """Detect if running in an AI IDE skill context"""
        # Check environment variables that indicate AI IDE context
        ai_ide_markers = [
            'CURSOR_SKILL_MODE',
            'WINDSURF_SKILL_MODE', 
            'COPILOT_SKILL_MODE',
            'AIDER_SKILL_MODE'
        ]
        
        for marker in ai_ide_markers:
            if os.environ.get(marker) == 'true':
                return True
        
        # Check if running in Cursor (via process detection or specific files)
        cursor_indicators = [
            '.cursor',
            '.cursorrules'
        ]
        
        cwd = os.getcwd()
        for indicator in cursor_indicators:
            if os.path.exists(os.path.join(cwd, indicator)):
                return True
        
        return False
    
    @classmethod
    def interactive_setup(cls):
        """Interactive configuration setup"""
        print("🔧 Marketing Writer Configuration")
        print("=" * 50)
        
        # Check for skill mode
        if cls._detect_skill_mode():
            print("\n✅ Detected AI IDE environment (Skill Mode)")
            print("   No API key needed - prompts will be sent to your IDE's AI")
            
            llm_config = LLMConfig(skill_mode=True)
            cls.set_llm_config(llm_config)
            return
        
        print("\nSelect mode:")
        print("1. Standalone Mode (direct API calls)")
        print("2. Skill Mode (for AI IDEs like Cursor)")
        
        mode_choice = input("\nChoice (1-2) [1]: ").strip() or "1"
        
        if mode_choice == "2":
            llm_config = LLMConfig(skill_mode=True)
            cls.set_llm_config(llm_config)
            print("\n✅ Skill Mode configured!")
            print("   Marketing Writer will generate prompts for your AI IDE to execute.")
            return
        
        # Standalone mode setup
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
            model=model,
            skill_mode=False
        )
        
        cls.set_llm_config(llm_config)
        print(f"\n✅ Standalone Mode configured!")
        print(f"   Provider: {provider}")
        print(f"   Model: {model}")

# Default prompts for each agent
AGENT_PROMPTS = {
    'strategist': """你是一个专业的营销策略分析师...""",
    'planner': """你是一个营销文案结构设计师...""",
    'writer': """你是一个专业的营销文案撰稿人...""",
    'editor': """你是一个资深的文案编辑...""",
    'critic': """你是一个严格的营销文案审核员..."""
}

def is_skill_mode_response(response) -> bool:
    """Check if response is a SkillModeResponse"""
    return isinstance(response, SkillModeResponse)

if __name__ == '__main__':
    # Test configuration
    ConfigManager.interactive_setup()
