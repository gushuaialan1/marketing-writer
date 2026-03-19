#!/usr/bin/env python3
"""
Writer Agent - Generates marketing copy content using LLM
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager, AGENT_PROMPTS

def run_writer(campaign_name, context=None):
    """Run Writer stage to generate copy content"""
    
    # Load config
    llm_config = ConfigManager.get_llm_config()
    if not llm_config:
        print("❌ LLM not configured. Run: marketing-writer config")
        return None
    
    client = LLMClient(llm_config)
    config = load_campaign_config(campaign_name)
    structure = load_stage_output(campaign_name, 'structure')
    
    if not structure:
        print("⚠️  No structure found. Run 'plan' stage first.")
        return None
    
    print(f"✍️  Writing content for: {config['product']}")
    print(f"   Platform: {config['platform']}")
    print(f"   Target words: {config['target_words']}")
    
    # Build prompt
    extra_context = f"\n额外背景信息：{context}\n" if context else ""
    
    prompt = f"""你是一个资深的营销文案撰稿人，擅长撰写高转化率的故事型营销软文。

文案结构设计：
{structure}

目标字数：{config['target_words']}字
目标平台：{config['platform']}
{extra_context}

写作要求：
1. 语言风格：口语化、有画面感、情感真挚
2. 避免营销腔和过度推销的语气
3. 通过具体细节和场景描写打动读者
4. 卖点要自然融入，不生硬
5. 钩子要吸引人，CTA要明确但不强势
6. 段落间要有自然过渡

请直接输出完整的文案内容，不需要解释说明。
"""
    
    # Call LLM
    print("   🤖 Calling LLM for writing...")
    messages = [
        {'role': 'system', 'content': '你是一个资深的营销文案撰稿人，擅长撰写故事型营销软文。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        draft_content = client.chat(messages)
        
        # Save output
        output_file = save_stage_output(campaign_name, 'draft', draft_content)
        
        # Word count check
        word_count = len(draft_content.replace(' ', '').replace('\n', ''))
        print(f"\n✅ Draft saved to: {output_file}")
        print(f"   Actual word count: {word_count} (target: {config['target_words']})")
        print("\n" + "="*60)
        print(draft_content[:800] + "..." if len(draft_content) > 800 else draft_content)
        print("="*60)
        
        return draft_content
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_writer(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print("Usage: python writer.py <campaign_name> [context]")
