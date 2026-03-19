#!/usr/bin/env python3
"""
Editor Agent - Polishes and refines marketing copy using LLM
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager

def run_editor(campaign_name):
    """Run Editor stage to polish copy"""
    
    # Load config
    llm_config = ConfigManager.get_llm_config()
    if not llm_config:
        print("❌ LLM not configured. Run: marketing-writer config")
        return None
    
    client = LLMClient(llm_config)
    config = load_campaign_config(campaign_name)
    draft = load_stage_output(campaign_name, 'draft')
    
    if not draft:
        print("⚠️  No draft found. Run 'write' stage first.")
        return None
    
    print(f"🎨 Editing: {config['product']}")
    
    # Build prompt
    prompt = f"""你是一个资深的文案编辑，擅长优化营销文案的表达和感染力。

原文案：
{draft}

请进行以下优化（保持原意不变）：

1. **语言优化**
   - 替换陈词滥调（如"震惊"、"不可思议"、"绝绝子"等）
   - 增加具体的画面感和细节
   - 让语言更口语化、自然

2. **节奏优化**
   - 调整句子长度，长短句交替
   - 优化段落长度，提高可读性
   - 确保段落间过渡自然

3. **表达优化**
   - 增强情感张力
   - 删减冗余表达
   - 强化关键信息

4. **平台适配**
   - 适配{config['platform']}平台的阅读习惯
   - 优化开头和结尾的吸引力

请直接输出优化后的完整文案，不需要解释修改理由。
"""
    
    # Call LLM
    print("   🤖 Calling LLM for editing...")
    messages = [
        {'role': 'system', 'content': '你是一个资深的文案编辑，擅长打磨营销文案的语言表达。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        edited_content = client.chat(messages)
        
        # Save output
        output_file = save_stage_output(campaign_name, 'edited', edited_content)
        
        print(f"\n✅ Edited version saved to: {output_file}")
        print("\n" + "="*60)
        print(edited_content[:800] + "..." if len(edited_content) > 800 else edited_content)
        print("="*60)
        
        return edited_content
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_editor(sys.argv[1])
    else:
        print("Usage: python editor.py <campaign_name>")
