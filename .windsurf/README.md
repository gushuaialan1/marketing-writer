# Windsurf Rules - Marketing Writer

## Setup

1. Copy `.windsurf/rules.json` to your project root
2. Or add to global Windsurf rules:
   - Open Windsurf → Settings → AI Rules
   - Click "Add Rule" → "Import from File"
   - Select `.windsurf/rules.json`

## Usage

Windsurf will automatically apply these rules when you request marketing copy.

Just type:
```
帮我写一篇关于《产品名》的营销文案
```

Windsurf will:
1. ✅ Use 5-stage emotional curve
2. ✅ Check for banned phrases
3. ✅ Apply replacements automatically

## Commands (Prefix with /)

```
/marketing-write 产品名 类型 字数
/marketing-plan 产品名
/marketing-edit 文案内容
/marketing-audit 文案内容
```

## Example

```
/marketing-write 《漫画版天机》 book 1200
```

Windsurf will generate copy following the emotional engineering framework.
