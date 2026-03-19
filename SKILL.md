---
name: marketing-writer
description: "Multi-agent marketing copywriting assistant - creates persuasive marketing content through a 5-stage pipeline (Strategist → Planner → Writer → Editor → Critic). Inspired by inkos novel-writing architecture, adapted for marketing scenarios. Use when creating marketing copy for products, books, services, or campaigns."
---

# Marketing Writer

A multi-agent marketing copywriting system that produces persuasive, conversion-optimized marketing content through a structured pipeline.

## Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Strategist │ → │   Planner   │ → │   Writer    │ → │   Editor    │ → │   Critic    │
│  (策略师)    │    │  (架构师)    │    │  (撰稿人)    │    │  (润色师)    │    │  (质检员)    │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
     分析目标              设计结构            撰写内容            优化表达            合规检查
   提取核心卖点         确定钩子+框架       分段产出文案        打磨语言风格        检查违规/效果
```

## Quick Start

```bash
# Initialize a project
marketing-writer init my-campaign

# Create a campaign
marketing-writer campaign create \
  --product "《深度工作》书籍" \
  --type book \
  --platform wechat \
  --words 1500

# Run full pipeline
marketing-writer run --campaign my-campaign
```

## Workflow

### Stage 1: Strategist (策略分析)

Analyzes product information to extract:
- Core selling points
- Target audience pain points
- Emotional anchor
- Differentiation positioning

Input: Product description, reviews, competitive analysis
Output: `strategy.md` - Marketing strategy document

### Stage 2: Planner (结构设计)

Designs copy structure based on strategy:
- Hook candidates (3-5 options)
- Content framework (AIDA/PAS/Story/Listicle)
- Section breakdown with word counts

Output: `structure.md` - Copy blueprint

### Stage 3: Writer (内容创作)

Generates content section by section:
- Draft phase: Creative writing
- Settlement phase: Update context for consistency

Output: Raw copy in `drafts/`

### Stage 4: Editor (润色优化)

Polishes the copy for:
- Conversational tone
- Vivid imagery
- Rhythm and pacing
- Style consistency

Output: Polished copy

### Stage 5: Critic (审核质检)

8-dimension quality check:
1. Hook strength - Does it grab attention in 3 seconds?
2. Pain point precision - Will the target audience resonate?
3. Selling point clarity - Is the core benefit obvious?
4. Trust building - Are there credentials/evidence?
5. CTA clarity - Is the call-to-action clear?
6. Compliance safety - Any exaggeration/violations?
7. Rhythm flow - Is the reading experience smooth?
8. Emotional arc - Is there ups and downs?

Output: Audit report with scores and revision suggestions

## Commands

| Command | Description |
|---------|-------------|
| `init <name>` | Initialize a new project |
| `campaign create` | Create a new marketing campaign |
| `campaign list` | List all campaigns |
| `analyze` | Run Strategist stage |
| `plan` | Run Planner stage |
| `write` | Run Writer stage |
| `edit` | Run Editor stage |
| `audit` | Run Critic stage |
| `run` | Run full pipeline |
| `export` | Export final copy |

## References

- [Marketing Frameworks](references/marketing_frameworks.md) - AIDA, PAS, Story, Listicle patterns
- [Hook Patterns](references/hook_patterns.md) - Hook templates and examples
- [Compliance Rules](references/compliance_rules.md) - Marketing compliance guidelines

## Templates

Located in `assets/templates/`:
- `story_short.md` - Story-driven soft article
- `listicle.md` - List-based content
- `comparison.md` - Comparison-based content
