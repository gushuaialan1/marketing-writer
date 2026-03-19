# Marketing Writer

A multi-agent marketing copywriting system that produces persuasive, conversion-optimized marketing content through a structured pipeline.

## Features

- **5-Stage Pipeline**: Strategist → Planner → Writer → Editor → Critic
- **Multiple Frameworks**: AIDA, PAS, Story-driven, Listicle
- **LLM Support**: OpenAI, Anthropic, Kimi, and custom OpenAI-compatible APIs
- **Template Library**: Pre-built templates for different content types
- **Quality Audit**: 8-dimension quality check with actionable feedback

## Installation

```bash
# Clone repository
git clone https://github.com/gushuaialan1/marketing-writer.git
cd marketing-writer

# Install dependencies
pip install -r requirements.txt

# Configure LLM
python scripts/cli.py config
```

## Quick Start

```bash
# Initialize a project
python scripts/cli.py init my-campaigns

# Create a campaign
python scripts/cli.py campaign create \
  --product "《深度工作》书籍" \
  --type book \
  --platform wechat \
  --words 1500

# Run full pipeline
python scripts/cli.py run --campaign 深度工作

# Export final copy
python scripts/cli.py export --campaign 深度工作 --format md
```

## Workflow

### Stage 1: Strategist (策略分析)
Analyzes product information to extract:
- Core selling points
- Target audience pain points
- Emotional anchor
- Differentiation positioning

### Stage 2: Planner (结构设计)
Designs copy structure based on strategy:
- Hook candidates (3-5 options)
- Content framework (AIDA/PAS/Story/Listicle)
- Section breakdown with word counts

### Stage 3: Writer (内容创作)
Generates content section by section using LLM

### Stage 4: Editor (润色优化)
Polishes the copy for:
- Conversational tone
- Vivid imagery
- Rhythm and pacing
- Style consistency

### Stage 5: Critic (审核质检)
8-dimension quality check:
1. Hook strength
2. Pain point precision
3. Selling point clarity
4. Trust building
5. CTA clarity
6. Compliance safety
7. Rhythm flow
8. Emotional arc

## Configuration

### LLM Providers

**OpenAI**:
```bash
python scripts/cli.py config
# Select option 1, enter your API key
```

**Kimi (Moonshot)**:
```bash
python scripts/cli.py config
# Select option 3, enter your API key
```

**Custom OpenAI-compatible API**:
```bash
python scripts/cli.py config
# Select option 4, enter base URL and model name
```

### Manual Configuration

Edit `~/.marketing-writer-config.json`:

```json
{
  "llm": {
    "provider": "openai",
    "api_key": "sk-...",
    "base_url": "https://api.openai.com/v1",
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 4096
  }
}
```

## Usage Examples

### Story-Driven Marketing Article

```bash
# Create campaign for a book
python scripts/cli.py campaign create \
  --product "《深度工作》" \
  --type book \
  --platform wechat \
  --words 1500

# Run full pipeline
python scripts/cli.py run --campaign 深度工作
```

### Step-by-Step Control

```bash
# Run individual stages
python scripts/cli.py analyze --campaign my-product --input product_info.md
python scripts/cli.py plan --campaign my-product --framework AIDA --hook-type story
python scripts/cli.py write --campaign my-product --context "Target: busy professionals"
python scripts/cli.py edit --campaign my-product
python scripts/cli.py audit --campaign my-product
```

## Templates

Located in `assets/templates/`:

- `story_short.md` - Story-driven soft article
- `listicle.md` - List-based content
- `comparison.md` - Comparison-based content

## Project Structure

```
marketing-writer/
├── SKILL.md                      # Skill documentation
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── scripts/
│   ├── cli.py                   # Main CLI entry
│   ├── llm_client.py            # LLM client and config
│   ├── strategist.py            # Stage 1: Strategy analysis
│   ├── planner.py               # Stage 2: Structure design
│   ├── writer.py                # Stage 3: Content writing
│   ├── editor.py                # Stage 4: Copy editing
│   ├── critic.py                # Stage 5: Quality audit
│   └── utils.py                 # Utility functions
├── references/
│   ├── marketing_frameworks.md  # AIDA, PAS, etc.
│   ├── hook_patterns.md         # Hook templates
│   └── compliance_rules.md      # Compliance guidelines
└── assets/templates/            # Content templates
```

## Testing

Run the quick test script:

```bash
python test_pipeline.py
```

This will:
1. Create a temporary test project
2. Create a sample campaign
3. Run the full pipeline
4. Display results

## License

MIT

## Acknowledgments

Inspired by [inkos](https://github.com/Narcooo/inkos) - A multi-agent novel writing system.
