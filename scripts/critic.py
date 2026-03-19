#!/usr/bin/env python3
"""
Critic Agent - Quality audit with emotional engineering dimensions
"""

import json
from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager

# 禁用词清单
BANNED_PHRASES = [
    "净身出户", "摔门而去",
    "砸窗户", "跳过中介",
    "送茅台", "找零钱",
    "偷食材", "厨师长",
    "铲硬币", "送鸡蛋", "引流",
    "真正的高手不是去解决问题",
    "真正的高手不是解决问题",
    "这世界是懂人心者的世界",
    "这世界是通人性者的世界",
    "情商比智商更重要",
    "富在术数，不在劳身",
    "利在势局，不在力耕",
    "在这个情商比智商更重要的时代",
    "在这个情商重于智商的时代",
    "高手办事总是滴水不漏",
    "暗藏玄机",
]

def check_banned_phrases(content):
    """Check for cliché phrases"""
    found = []
    for phrase in BANNED_PHRASES:
        if phrase in content:
            found.append(phrase)
    return found

def run_critic(campaign_name, auto_fix=False):
    """Run Critic stage to audit copy with emotional engineering"""
    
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
    
    print(f"🔍 Auditing with emotional engineering: {config['product']}")
    
    # Check for banned phrases
    banned_found = check_banned_phrases(edited)
    if banned_found:
        print(f"\n⚠️  检测到 {len(banned_found)} 个陈词滥调：")
        for phrase in banned_found:
            print(f"   - {phrase}")
    
    # Build prompt with emotional engineering dimensions
    prompt = f"""你是一个严格的营销文案质检员，精通「情绪工程」评估。

文案内容：
{edited}

目标平台：{config['platform']}

## 审核维度（10维度）

### 传统维度（8个）
1. **钩子强度** - 开头是否能在3秒内抓住注意力？
2. **痛点精准度** - 目标受众是否会产生强烈共鸣？
3. **卖点清晰度** - 核心卖点是否明确、突出？
4. **信任建立** - 是否有足够的背书、证据或可信度？
5. **CTA明确度** - 行动号召是否清晰、有吸引力？
6. **合规安全性** - 是否有夸大、虚假宣传或违规表述？
7. **节奏流畅度** - 阅读体验是否顺畅，段落是否合理？
8. **情感曲线** - 全文是否有起伏变化，不是平铺直叙？

### 情绪工程维度（2个新增）
9. **情绪节奏精准度**（1-10分）
   - 0-5%：是否有「反常」或「悬念」？
   - 5-15%：读者能否感受到主角的「具体痛点」？
   - 15-25%：是否有「微小胜利」让读者产生「我也能做到」？
   - 25-50%：中段案例是否至少有1个「认知颠覆」而非「技巧展示」？
   - 50-65%：是否有「反转」或「认知升级」时刻？
   - 65-85%：高潮是否是「对方主动认输」而非「主角单方面赢」？
   - 85-95%：金句是否是「可传播」的？（读者会想截图发朋友圈）
   - 95-100%：CTA是否制造了「如果不行动就会后悔」的紧迫感？

10. **陈词滥控制度**（1-10分）
    - 是否避免了「净身出户」「砸窗户租房」「送茅台找零钱」等老套桥段？
    - 是否避免了「真正的高手不是解决问题」「这世界是懂人心者的世界」等 cliché 金句？
    - 是否有新鲜的「微小胜利」案例（如被插队时的幽默回应）？
    - 是否有「认知颠覆」而非「技巧展示」？
    - 金句是否是「悖论型」「具象型」「反转型」而非「万能型」？

## 禁用词清单（出现即扣分）
{chr(10).join(['- ' + phrase for phrase in BANNED_PHRASES])}

## 输出格式（JSON）
{{
  "overall_score": 8.2,
  "passed": true,
  "emotional_engineering_score": 8.5,
  "dimensions": [
    {{"name": "钩子强度", "score": 8, "passed": true, "comment": "..."}},
    {{"name": "痛点精准度", "score": 7, "passed": true, "comment": "..."}},
    {{"name": "卖点清晰度", "score": 8, "passed": true, "comment": "..."}},
    {{"name": "信任建立", "score": 7, "passed": true, "comment": "..."}},
    {{"name": "CTA明确度", "score": 8, "passed": true, "comment": "..."}},
    {{"name": "合规安全性", "score": 9, "passed": true, "comment": "..."}},
    {{"name": "节奏流畅度", "score": 8, "passed": true, "comment": "..."}},
    {{"name": "情感曲线", "score": 7, "passed": true, "comment": "..."}},
    {{"name": "情绪节奏精准度", "score": 8, "passed": true, "comment": "..."}},
    {{"name": "陈词滥控制度", "score": 9, "passed": true, "comment": "..."}}
  ],
  "cliche_issues": ["检测到的陈词滥调1", "检测到的陈词滥调2"],
  "emotional_issues": ["情绪工程问题1", "情绪工程问题2"],
  "issues": ["其他问题1", "其他问题2"],
  "suggestions": ["建议1", "建议2"],
  "revision_needed": false
}}
"""
    
    # Call LLM
    print("   🤖 Calling LLM for emotional engineering audit...")
    messages = [
        {'role': 'system', 'content': '你是一个严格的营销文案质检员，精通情绪工程学和反 cliché 审查。'},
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
                'emotional_engineering_score': 0,
                'dimensions': [],
                'cliche_issues': banned_found,
                'emotional_issues': [],
                'issues': ['Failed to parse audit response'],
                'suggestions': [],
                'raw_response': audit_response
            }
        
        # Add banned phrases to issues if found
        if banned_found and 'cliche_issues' not in audit_json:
            audit_json['cliche_issues'] = banned_found
        elif banned_found:
            audit_json['cliche_issues'] = audit_json.get('cliche_issues', []) + banned_found
        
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
    
    report = f"""# 营销文案审核报告（情绪工程版）

## 总体评分: {audit_json.get('overall_score', 0)}/10

**状态**: {'✅ 通过' if audit_json.get('passed') else '⚠️ 需修改'}

**情绪工程专项评分**: {audit_json.get('emotional_engineering_score', 0)}/10

---

## 维度评分

"""
    
    traditional_dims = []
    emotional_dims = []
    
    for dim in audit_json.get('dimensions', []):
        name = dim.get('name', 'Unknown')
        if '情绪' in name or '陈词' in name:
            emotional_dims.append(dim)
        else:
            traditional_dims.append(dim)
    
    # Traditional dimensions
    report += "### 传统维度\n\n"
    for dim in traditional_dims:
        status = '✅' if dim.get('passed') else '❌'
        report += f"**{status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10**\n\n{dim.get('comment', '无评论')}\n\n---\n\n"
    
    # Emotional engineering dimensions
    report += "\n### 情绪工程维度\n\n"
    for dim in emotional_dims:
        status = '✅' if dim.get('passed') else '❌'
        report += f"**{status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10**\n\n{dim.get('comment', '无评论')}\n\n---\n\n"
    
    # Cliché issues
    if audit_json.get('cliche_issues'):
        report += """\n## 陈词滥调问题

"""
        for i, issue in enumerate(audit_json['cliche_issues'], 1):
            report += f"{i}. ⚠️ {issue}\n"
    
    # Emotional issues
    if audit_json.get('emotional_issues'):
        report += """\n## 情绪工程问题

"""
        for i, issue in enumerate(audit_json['emotional_issues'], 1):
            report += f"{i}. {issue}\n"
    
    # Other issues
    if audit_json.get('issues'):
        report += """\n## 其他问题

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

*审核由 Critic Agent（情绪工程版）完成*
"""
    
    return report

def display_audit_summary(audit_json):
    """Display audit summary"""
    
    print("\n" + "="*60)
    print("审核汇总（情绪工程版）")
    print("="*60)
    print(f"\n总体评分: {audit_json.get('overall_score', 0)}/10")
    print(f"情绪工程评分: {audit_json.get('emotional_engineering_score', 0)}/10")
    print(f"状态: {'✅ 通过' if audit_json.get('passed') else '⚠️ 需修改'}")
    
    # Group dimensions
    traditional = []
    emotional = []
    
    for dim in audit_json.get('dimensions', []):
        name = dim.get('name', 'Unknown')
        if '情绪' in name or '陈词' in name:
            emotional.append(dim)
        else:
            traditional.append(dim)
    
    print("\n传统维度:")
    for dim in traditional:
        status = '✅' if dim.get('passed') else '❌'
        print(f"  {status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10")
    
    print("\n情绪工程维度:")
    for dim in emotional:
        status = '✅' if dim.get('passed') else '❌'
        print(f"  {status} {dim.get('name', 'Unknown')}: {dim.get('score', 0)}/10")
    
    if audit_json.get('cliche_issues'):
        print("\n陈词滥调问题:")
        for issue in audit_json['cliche_issues'][:5]:
            print(f"  ⚠️ {issue}")
    
    print("="*60)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        auto_fix = '--fix' in sys.argv
        run_critic(sys.argv[1], auto_fix)
    else:
        print("Usage: python critic.py <campaign_name> [--fix]")
