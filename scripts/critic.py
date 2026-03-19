#!/usr/bin/env python3
"""
Critic Agent - Quality audit and compliance check using LLM
"""

import json
from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager

def run_critic(campaign_name, auto_fix=False):
    """Run Critic stage to audit copy quality"""
    
    # Load config
    llm_config = ConfigManager.get_llm_config()
    if not llm_config:
        print("❌ LLM not configured. Run: marketing-writer config")
        return None
    
    client = LLMClient(llm_config)
    config = load_campaign_config(campaign_name)
    edited = load_stage_output(campaign_name, 'edited')
    
    if not edited:
        print("⚠️  No edited content found. Run 'edit' stage first.")
        return None
    
    print(f"🔍 Auditing: {config['product']}")
    
    # Build prompt
    prompt = f"""你是一个严格的营销文案质检员。请对以下文案进行8维度质量审核。

文案内容：
{edited}

目标平台：{config['platform']}

请从以下8个维度进行评分（1-10分），并给出具体建议：

1. **钩子强度** - 开头是否能在3秒内抓住注意力？
2. **痛点精准度** - 目标受众是否会产生强烈共鸣？
3. **卖点清晰度** - 核心卖点是否明确、突出？
4. **信任建立** - 是否有足够的背书、证据或可信度？
5. **CTA明确度** - 行动号召是否清晰、有吸引力？
6. **合规安全性** - 是否有夸大、虚假宣传或违规表述？
7. **节奏流畅度** - 阅读体验是否顺畅，段落是否合理？
8. **情感曲线** - 全文是否有起伏变化，不是平铺直叙？

请以JSON格式输出：
{{
  "overall_score": 8.2,
  "passed": true,
  "dimensions": [
    {{"name": "钩子强度", "score": 8, "passed": true, "comment": "..."}},
    ...
  ],
  "issues": ["问题1", "问题2"],
  "suggestions": ["建议1", "建议2"],
  "revision_needed": false
}}
"""
    
    # Call LLM
    print("   🤖 Calling LLM for audit...")
    messages = [
        {'role': 'system', 'content': '你是一个严格的营销文案质检员，客观评估文案质量。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        audit_response = client.chat(messages)
        
        # Try to parse JSON
        try:
            # Find JSON in response
            json_start = audit_response.find('{')
            json_end = audit_response.rfind('}')
            if json_start != -1 and json_end != -1:
                audit_json = json.loads(audit_response[json_start:json_end+1])
            else:
                audit_json = json.loads(audit_response)
        except json.JSONDecodeError:
            # If not valid JSON, treat as text
            audit_json = {
                'overall_score': 0,
                'passed': False,
                'dimensions': [],
                'issues': ['Failed to parse audit response'],
                'suggestions': [],
                'raw_response': audit_response
            }
        
        # Generate report
        report_content = generate_audit_report(audit_json, edited)
        output_file = save_stage_output(campaign_name, 'audit', report_content)
        
        print(f"\n✅ Audit report saved to: {output_file}")
        
        # Display summary
        display_audit_summary(audit_json)
        
        if auto_fix and not audit_json.get('passed', False):
            print("\n🔄 Auto-fix not yet implemented. Please review issues manually.")
        
        return audit_json
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

def generate_audit_report(audit_json, content):
    """Generate human-readable audit report"""
    
    report = f"""# 营销文案审核报告

## 总体评分: {audit_json.get('overall_score', 0)}/10

**状态**: {'✅ 通过' if audit_json.get('passed') else '⚠️ 需修改'}

---

## 维度评分

"""
    
    for dim in audit_json.get('dimensions', []):
        status = '✅' if dim.get('passed') else '❌'
        report += f"""### {status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10

{dim.get('comment', '无评论')}

---

"""
    
    if audit_json.get('issues'):
        report += """## 发现的问题

"""
        for i, issue in enumerate(audit_json['issues'], 1):
            report += f"{i}. {issue}\n"
    
    if audit_json.get('suggestions'):
        report += """

## 改进建议

"""
        for i, suggestion in enumerate(audit_json['suggestions'], 1):
            report += f"{i}. {suggestion}\n"
    
    report += """

---

*审核由 Critic Agent 完成*
"""
    
    return report

def display_audit_summary(audit_json):
    """Display audit summary"""
    
    print("\n" + "="*60)
    print("审核汇总")
    print("="*60)
    print(f"\n总体评分: {audit_json.get('overall_score', 0)}/10")
    print(f"状态: {'✅ 通过' if audit_json.get('passed') else '⚠️ 需修改'}")
    print("\n维度评分:")
    
    for dim in audit_json.get('dimensions', []):
        status = '✅' if dim.get('passed') else '❌'
        print(f"  {status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10")
    
    if audit_json.get('issues'):
        print("\n主要问题:")
        for issue in audit_json['issues'][:3]:  # Show top 3
            print(f"  - {issue}")
    
    print("="*60)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        auto_fix = '--fix' in sys.argv
        run_critic(sys.argv[1], auto_fix)
    else:
        print("Usage: python critic.py <campaign_name> [--fix]")
