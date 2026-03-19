# Marketing Writer

A multi-agent marketing copywriting system with **Emotional Engineering** support. Produces persuasive, conversion-optimized marketing content through a structured pipeline.

## ✨ Key Features

- **🎭 Emotional Engineering**: 5-stage emotional curve (Hook → Small Win → Cognitive Shift → Opponent Surrenders → CTA)
- **🚫 Zero Cliché Detection**: Automatic detection and replacement of overused phrases
- **🔄 Dual Mode Support**: 
  - **Standalone Mode**: Direct LLM API calls (requires key)
  - **Skill Mode**: Generates prompts for AI IDEs like Cursor (no key needed)
- **📊 10-Dimension Quality Audit**: Including emotional rhythm and cliché control

## 🚀 Quick Start

### Option 1: Cursor / AI IDE (Skill Mode - No API Key)

Install as Cursor skill:
```bash
# Copy skill files to Cursor directory
cp -r .cursor/* ~/.cursor/skills/marketing-writer/
```

Then in Cursor:
```
@marketing-writer 帮我为《产品名》生成一篇营销文案
```

Or step by step:
```
@marketing-writer.plan 设计文案结构
@marketing-writer.write 撰写初稿
@marketing-writer.edit 优化文案
@marketing-writer.audit 质检评分
```

### Option 2: Standalone CLI (Requires API Key)

```bash
# Clone and setup
git clone https://github.com/gushuaialan1/marketing-writer.git
cd marketing-writer
pip install -r requirements.txt

# Configure LLM
python scripts/cli.py config

# Initialize project
python scripts/cli.py init my-campaigns
cd my-campaigns

# Create and run campaign
python scripts/cli.py campaign create \
  --product "《漫画版天机》" \
  --type book \
  --platform wechat \
  --words 1200

python scripts/cli.py run --campaign 漫画版天机
```

## 🎭 Emotional Engineering Framework

### 5-Stage Emotional Curve

| Stage | Content | Word % | Key Element |
|-------|---------|--------|-------------|
| **1. Hook** | Hidden sacrifice / Information gap | 10% | Relatable but unusual |
| **2. Small Win** | Achievable micro-victory | 20% | "I can do this too" |
| **3. Cognitive Shift** | Redefine the problem | 30% | Mindset upgrade, not technique |
| **4. Climax** | Opponent surrenders | 20% | They admit defeat/changes |
| **5. CTA** | Urgency + Product | 20% | "Don't wait for failure" |

### Banned Phrases (Auto-detected)

| ❌ Banned | ✅ Replacement |
|-----------|---------------|
| 净身出户 | "Took all debt, left all assets" |
| 砸窗户租房 | "Slipped a handwritten letter" |
| 送茅台找零钱 | "Left a handwritten card" |
| 真正的高手不是解决问题 | "True wisdom is involving others" |
| 这世界是懂人心者的世界 | "Make key people need you" |
| 情商比智商更重要 | Show through specific cases |

## 📁 Project Structure

```
marketing-writer/
├── .cursor/                     # Cursor Skill config
│   ├── skill.json              # Skill definition
│   └── README.md               # Cursor usage guide
├── scripts/
│   ├── cli.py                  # CLI entry
│   ├── llm_client.py           # Dual mode LLM client ⭐
│   ├── planner.py              # Emotional engineering planner ⭐
│   ├── writer.py               # Content writer
│   ├── editor.py               # Cliché checker ⭐
│   └── critic.py               # 10-dimension audit ⭐
├── references/
│   ├── marketing_frameworks.md
│   ├── hook_patterns.md
│   └── compliance_rules.md
└── assets/
    └── templates/
```

## ⚙️ Configuration

### For Standalone Mode

```bash
python scripts/cli.py config
```

Select mode:
- `1` = Standalone (requires API key)
- `2` = Skill Mode (for AI IDEs, no key needed)

Or manually edit `~/.marketing-writer-config.json`:

```json
{
  "llm": {
    "provider": "openai",
    "api_key": "sk-...",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-4",
    "skill_mode": false
  }
}
```

### For Skill Mode (Cursor)

Skill mode is auto-detected when:
1. Environment variable `CURSOR_SKILL_MODE=true` is set
2. `.cursor` or `.cursorrules` file exists in project root
3. Manually selected during config

In skill mode, the tool generates prompts instead of calling APIs.

## 📝 Usage Examples

### Example 1: Story-Driven Article (CLI)

```bash
# Create campaign
python scripts/cli.py campaign create \
  --product "《漫画版天机》儿童情商书" \
  --type book \
  --platform wechat \
  --words 1200

# Run with emotional engineering
python scripts/cli.py analyze --campaign 漫画版天机
python scripts/cli.py plan --campaign 漫画版天机 --hook-type emotional
python scripts/cli.py write --campaign 漫画版天机
python scripts/cli.py edit --campaign 漫画版天机
python scripts/cli.py audit --campaign 漫画版天机
```

### Example 2: In Cursor (Skill Mode)

```
User: @marketing-writer 帮我写一篇关于儿童情商培养书的文案

Cursor: [Generates prompt using marketing-writer skill]

I'll help you create a marketing copy for a children's emotional intelligence book. 
Let me design the emotional structure first...

[Prompt sent to LLM]

Here's the generated copy structure based on emotional engineering:

**Stage 1 - Hook (Hidden Sacrifice)**
Mother wakes up at 5:30 AM for 3 years to make breakfast...

[Continues with full 5-stage structure]
```

## 🧪 Testing

```bash
# Run all stages manually
cd test-project
PYTHONPATH=.. python3 ../scripts/planner.py test-campaign Story emotional
PYTHONPATH=.. python3 ../scripts/writer.py test-campaign
PYTHONPATH=.. python3 ../scripts/editor.py test-campaign
PYTHONPATH=.. python3 ../scripts/critic.py test-campaign
```

## 📚 Documentation

- `SKILL.md` - Detailed skill documentation
- `情绪工程增强模块.md` - Emotional engineering module (Chinese)
- `故事素材分析报告.md` - Story pattern analysis (Chinese)
- `.cursor/README.md` - Cursor skill usage guide

## 🔧 Advanced: Customizing for Other AI IDEs

To add support for other AI IDEs (Windsurf, Copilot, etc.):

1. Add detection in `llm_client.py`:
```python
ai_ide_markers = [
    'CURSOR_SKILL_MODE',
    'WINDSURF_SKILL_MODE',
    'COPILOT_SKILL_MODE',
]
```

2. Create skill config in `.windsurf/skill.json` (similar to `.cursor/skill.json`)

## 📝 License

MIT

## 🙏 Acknowledgments

- Inspired by [inkos](https://github.com/Narcooo/inkos) - Multi-agent novel writing
- Emotional engineering framework based on viral Chinese marketing content analysis
