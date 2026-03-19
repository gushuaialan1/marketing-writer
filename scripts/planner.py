#!/usr/bin/env python3
"""
Planner Agent - Designs copy structure and framework using LLM
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager, AGENT_PROMPTS

def run_planner(campaign_name, framework='Story', hook_type='story'):
    """Run Planner stage to design copy structure"""
    
    # Load config
    llm_config = ConfigManager.get_llm_config()
    if not llm_config:
        print("❌ LLM not configured. Run: marketing-writer config")
        return None
    
    client = LLMClient(llm_config)
    config = load_campaign_config(campaign_name)
    product = config['product']
    target_words = config['target_words']
    
    # Load strategy if available
    strategy = load_stage_output(campaign_name, 'strategy')
    if not strategy:
        print("⚠️  No strategy found. Run 'analyze' stage first.")
        return None
    
    print(f"📐 Planning structure for: {product}")
    print(f"   Framework: {framework}")
    print(f"   Target words: {target_words}")
    
    # Build prompt
    hook_prompts = {
        'story': '个人故事型钩子 - 以真实经历开场',
        'scene': '场景描写型钩子 - 以具体画面带入',
        'data': '数据冲击型钩子 - 以统计数字引发思考',
        'question': '问题引导型钩子 - 以反问引发共鸣'
    }
    
    prompt = f"""你是一个专业的营销文案结构设计师。

营销策略分析：
{strategy}

请根据以上策略，设计一篇{target_words}字的营销文案结构。

要求：
1. 使用{framework}框架
2. 钩子类型：{hook_prompts.get(hook_type, hook_type)}
3. 提供3个不同的钩子候选方案
4. 详细规划每个部分的内容要点和字数分配
5. 确保结构符合营销心理学（痛点→共鸣→解决方案→行动号召）

请用中文输出完整的结构设计文档。
"""
    
    # Call LLM
    print("   🤖 Calling LLM for planning...")
    messages = [
        {'role': 'system', 'content': '你是一个专业的文案结构设计师，擅长设计高转化率的营销文案结构。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        structure_content = client.chat(messages)
        
        # Save output
        output_file = save_stage_output(campaign_name, 'structure', structure_content)
        
        print(f"\n✅ Structure saved to: {output_file}")
        print("\n" + "="*60)
        print(structure_content[:800] + "..." if len(structure_content) > 800 else structure_content)
        print("="*60)
        
        return structure_content
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_planner(
            sys.argv[1],
            sys.argv[2] if len(sys.argv) > 2 else 'Story',
            sys.argv[3] if len(sys.argv) > 3 else 'story'
        )
    else:
        print("Usage: python planner.py <campaign_name> [framework] [hook_type]")
