#!/usr/bin/env python3
"""
Editor Agent - Polishes copy with emotional engineering checks
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager

# 禁用词清单（陈词滥调）
BANNED_PHRASES = [
    # 老套桥段
    "净身出户", "摔门而去",
    "砸窗户", "跳过中介",
    "送茅台", "找零钱",
    "偷食材", "厨师长",
    "铲硬币", "送鸡蛋", "引流",
    
    #  cliché 金句
    "真正的高手不是去解决问题",
    "真正的高手不是解决问题",
    "这世界是懂人心者的世界",
    "这世界是通人性者的世界",
    "情商比智商更重要",
    "富在术数，不在劳身",
    "利在势局，不在力耕",
    "在这个情商比智商更重要的时代",
    "在这个情商重于智商的时代",
    
    # 过度使用的表达
    " shocked ", "震惊", "不可思议", "绝绝子",
    "高手办事总是滴水不漏",
    "暗藏玄机",
]

def check_banned_phrases(content):
    """Check for cliché phrases and return findings"""
    found = []
    for phrase in BANNED_PHRASES:
        if phrase in content:
            found.append(phrase)
    return found

def run_editor(campaign_name):
    """Run Editor stage to polish copy with emotional engineering"""
    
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
    
    print(f"🎨 Editing with emotional engineering: {config['product']}")
    
    # Check for banned phrases first
    banned_found = check_banned_phrases(draft)
    if banned_found:
        print(f"\n⚠️  检测到 {len(banned_found)} 个陈词滥调：")
        for phrase in banned_found:
            print(f"   - {phrase}")
        print("   将在编辑过程中优化...")
    
    # Build prompt with emotional engineering
    prompt = f"""你是一个资深的文案编辑，精通「情绪工程」优化。

原文案：
{draft}

## 编辑要求

### 1. 情绪节奏优化
检查并优化以下情绪曲线：
- [ ] 0-5%：是否有「反常」或「悬念」？
- [ ] 5-15%：读者能否感受到主角的「具体痛点」？
- [ ] 15-25%：是否有「微小胜利」让读者产生「我也能做到」的代入感？
- [ ] 25-50%：中段案例是否至少有1个「认知颠覆」而非「技巧展示」？
- [ ] 50-65%：是否有「反转」或「认知升级」时刻？
- [ ] 65-85%：高潮是否是「对方主动认输」而非「主角单方面赢」？
- [ ] 85-95%：金句是否是「可传播」的？（读者会想截图发朋友圈）
- [ ] 95-100%：CTA是否制造了「如果不行动就会后悔」的紧迫感？

### 2. 禁用词替换（必须执行）
以下词汇/表达出现时必须替换：

| 禁用词 | 替换建议 |
|--------|----------|
| 净身出户 | 「带走了所有债务，留下了所有资产」 |
| 砸窗户租房 | 「在门缝里塞了一封手写信」或「通过物业找到了房东」 |
| 送茅台+找零钱 | 「在门口放了一张手写卡片」或「通过共同朋友递了话」 |
| 处理偷食材厨师 | 「发现团队问题后，用了一个反向激励的办法」 |
| 真正的高手 | 「大多数人...但有一类人...」 |
| 懂人心/通人性 | 「读懂了规则背后的规则」 |
| 情商比智商 | 「让别人舒服的能力，和让自己不被欺负的底线」 |
| 真正的高手不是去解决问题，而是升高维度 | 「有时候，换个角度看问题，比解决问题本身更重要」 |
| 这世界是懂人心者的世界 | 「懂得规则的人，往往走得更远」 |

### 3. 语言优化
- 替换所有陈词滥调
- 增加具体的画面感和细节（动作、表情、环境）
- 让语言更口语化、自然
- 短句为主，每段不超过3行

### 4. 节奏优化
- 调整句子长度，长短句交替
- 优化段落长度，提高可读性
- 确保段落间过渡自然
- 每200字必须有一个「细节」或「动作」描写

### 5. 平台适配
- 适配{config['platform']}平台的阅读习惯
- 优化开头和结尾的吸引力

请直接输出优化后的完整文案，不需要解释修改理由。
"""
    
    # Call LLM
    print("   🤖 Calling LLM for emotional editing...")
    messages = [
        {'role': 'system', 'content': '你是一个资深的文案编辑，擅长情绪工程和反 cliché 表达。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        edited_content = client.chat(messages)
        
        # Post-check for banned phrases
        banned_remaining = check_banned_phrases(edited_content)
        if banned_remaining:
            print(f"\n⚠️  编辑后仍检测到 {len(banned_remaining)} 个陈词滥调：")
            for phrase in banned_remaining:
                print(f"   - {phrase}")
            print("   建议手动检查...")
        else:
            print("\n✅ 陈词滥调检查通过")
        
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
