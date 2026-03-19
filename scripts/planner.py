#!/usr/bin/env python3
"""
Planner Agent - Designs copy structure with emotional engineering
"""

from scripts.utils import load_campaign_config, load_stage_output, save_stage_output
from scripts.llm_client import LLMClient, ConfigManager, is_skill_mode_response

def run_planner(campaign_name, framework='Story', hook_type='emotional'):
    """Run Planner stage to design copy structure with emotional curve"""
    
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
    print(f"   Framework: {framework} (Emotional Engineering)")
    print(f"   Target words: {target_words}")
    
    # Build prompt with emotional engineering
    prompt = f"""你是一个专业的营销文案结构设计师，擅长「情绪工程」设计。

## 营销策略分析：
{strategy}

## 五段情绪曲线结构设计要求：

请设计一篇{target_words}字的营销文案结构，使用「五段情绪曲线」框架：

### 情绪曲线规划
```
情绪值
 10 |                                    ★ 终极爽点
    |                                   /
  8 |                              ★---
    |                             /     （正向爆发）
  6 |                        ★---
    |                       /           第三幕：认知颠覆
  4 |                  ★---
    |                 /                 第二幕：微小胜利
  2 |            ★---
    |           /                       第一幕：共情建立
  0 |------★---
    |
 -2 |  ★
    |   \\                               钩子：双重打击
 -4 |    ★
    |     \\                             触发点：隐形困境
 -6 |      ★
    |
    +----+----+----+----+----+----+----+----+----+----+
         0   10%  20%  30%  40%  50%  60%  70%  80%  100%
```

### 各幕设计要求：

**第一幕 钩子（0-10%，{int(target_words*0.1)}字）**
- 使用「信息差困境」或「隐形付出」类型
- 避免：离婚/背叛/净身出户等陈词滥调
- 可选创意：
  * 婆婆用方言议论媳妇，其实她听得懂
  * 每天早起做早餐，生病那天被抱怨
  * 善意被曲解（买的礼物被转手送人）
  * 家族群收入排行被@催报
  * 习惯性否定（每句话都被"但是"打断）

**第二幕 谷底+微小胜利（10-30%，{int(target_words*0.2)}字）**
- 谷底：展示「习惯性被忽视」而非重大打击
- 微小胜利（让读者觉得"我也能做到"）：
  * 被插队时："您着急您先，我正好想站会儿减减肥"
  * 被砍价时："可以，但我只能保证做一半质量，您选哪一半？"
  * 被遗忘聚餐：点了外卖送到现场
  * 被亲戚炫耀："是啊，他那么优秀，以后养老全靠他了"
  * 被甩锅：在群里@所有人"这活我接了，但得请大家周末一起加班配合"

**第三幕 中段-认知颠覆（30-60%，{int(target_words*0.3)}字）**
- 包含2个「认知颠覆」案例（不是技巧展示，是重新定义问题）
- 可选方向：
  * 员工消极→把KPI改成"客户感谢信数量"
  * 客户砍价→涨价并限量
  * 被抄袭→主动公开配方
  * 团队内斗→制造外部敌人
  * 产品滞销→改成"会员制"，不卖产品卖"身份"

**第四幕 高潮-正向爆发（60-80%，{int(target_words*0.2)}字）**
- 高潮设计：对方「主动认输」而非主角单方面赢
- 可选技巧：
  * 沉默压制：被挑衅时微笑沉默3秒
  * 借力打力："是啊，我靠的就是每天工作14小时的关系"
  * 降维安慰：对手失败后夸他"能力强，只是运气不好"
  * 公开致谢：领奖时"感谢那些曾经看不起我的人"

**第五幕 金句+CTA（80-100%，{int(target_words*0.2)}字）**
- 金句要求（避免陈词滥调）：
  * 禁用："这世界是懂人心者的世界""真正的高手不是解决问题"
  * 改用：悖论型/具象型/反转型/留白型
- CTA要求：
  * 制造「不行动就会后悔」的紧迫感
  * 强调「普通家庭孩子更需要这个」

### 禁用词清单（绝对不能出现）：
- 净身出户、摔门而去
- 砸窗户跳过中介、送茅台+找零钱、处理偷食材厨师
- 铲硬币/送鸡蛋引流
- 真正的高手不是解决问题
- 这世界是懂人心者的世界
- 情商比智商更重要

### 输出格式：
请提供：
1. 完整的情绪曲线设计说明
2. 3个不同的钩子候选方案（符合「信息差困境」或「隐形付出」）
3. 详细的每幕内容要点和字数分配
4. 2个「认知颠覆」案例的具体设计
5. 高潮「让对方认输」的场景设计
6. 3条符合要求的金句候选

请用中文输出完整的结构设计文档。
"""
    
    # Call LLM
    print("   🤖 Calling LLM for emotional engineering planning...")
    messages = [
        {'role': 'system', 'content': '你是一个专业的文案结构设计师，精通情绪工程学和营销心理学。'},
        {'role': 'user', 'content': prompt}
    ]
    
    try:
        structure_content = client.chat(
            messages,
            skill_metadata={
                'stage': 'planner',
                'product': product,
                'framework': framework,
                'hook_type': hook_type
            }
        )
        
        # Handle skill mode response
        if is_skill_mode_response(structure_content):
            print("\n🎭 Running in Skill Mode - Prompt generated")
            print("="*60)
            print(structure_content)
            print("="*60)
            print("\n💡 Please execute the prompt above with your AI IDE.")
            
            # Also save the prompt for reference
            output_file = save_stage_output(campaign_name, 'structure_prompt', str(structure_content))
            print(f"\n📝 Prompt saved to: {output_file}")
            return structure_content
        
        # Save output (standalone mode)
        output_file = save_stage_output(campaign_name, 'structure', structure_content)
        
        print(f"\n✅ Emotional structure saved to: {output_file}")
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
            sys.argv[3] if len(sys.argv) > 3 else 'emotional'
        )
    else:
        print("Usage: python planner.py <campaign_name> [framework] [hook_type]")
