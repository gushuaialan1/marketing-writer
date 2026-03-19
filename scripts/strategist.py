#!/usr/bin/env python3
"""
Strategist Agent - Analyzes product and extracts marketing strategy using LLM
"""

import os
import json
from scripts.utils import load_campaign_config, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager, AGENT_PROMPTS

def run_strategist(campaign_name, input_file=None):
    """Run Strategist stage to analyze product and create marketing strategy"""
    
    # Load config
    llm_config = ConfigManager.get_llm_config()
    if not llm_config:
        print("❌ LLM not configured. Run: marketing-writer config")
        return None
    
    client = LLMClient(llm_config)
    config = load_campaign_config(campaign_name)
    product = config['product']
    product_type = config['type']
    
    print(f"🔍 Analyzing product: {product}")
    print(f"   Type: {product_type}")
    
    # Read product info if provided
    product_info = f"产品名称: {product}\n产品类型: {product_type}\n\n"
    if input_file and os.path.exists(input_file):
        with open(input_file, 'r', encoding='utf-8') as f:
            product_info += f.read()
        print(f"   Input file: {input_file}")
    else:
        # Generate basic prompts based on product type
        if product_type == 'book':
            product_info += """
请分析这本书籍，提取以下信息：
1. 书籍的核心主题和解决的问题
2. 目标读者群体（年龄、职业、痛点）
3. 书籍的核心卖点（为什么值得读）
4. 作者背景或权威性
5. 与同类书籍的差异化
6. 读者读完后的预期收获

请用中文输出结构化的分析结果。"""
        elif product_type == 'product':
            product_info += """
请分析这个产品，提取以下信息：
1. 产品功能和核心用途
2. 目标用户群体特征
3. 解决的核心痛点
4. 与竞品的差异化优势
5. 使用场景
6. 购买动机和决策因素

请用中文输出结构化的分析结果。"""
        elif product_type == 'service':
            product_info += """
请分析这个服务，提取以下信息：
1. 服务内容和交付方式
2. 目标客户群体
3. 解决的核心问题
4. 服务的独特价值
5. 客户使用前后的变化
6. 信任建立要素

请用中文输出结构化的分析结果。"""
    
    # Build prompt
    prompt = AGENT_PROMPTS['strategist'].format(product_info=product_info)
    
    # Call LLM
    print("   🤖 Calling LLM for analysis...")
    messages = [
        {'role': 'system', 'content': '你是一个专业的营销策略分析师。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        strategy_content = client.chat(messages)
        
        # Save output
        output_file = save_stage_output(campaign_name, 'strategy', strategy_content)
        
        print(f"\n✅ Strategy saved to: {output_file}")
        print("\n" + "="*60)
        print(strategy_content[:800] + "..." if len(strategy_content) > 800 else strategy_content)
        print("="*60)
        
        return strategy_content
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        run_strategist(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print("Usage: python strategist.py <campaign_name> [input_file]")
