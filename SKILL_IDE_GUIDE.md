# AI IDE Skill 安装指南

Marketing Writer 支持多种 AI IDE，选择适合你的工具：

---

## 📋 快速选择

| IDE | 配置文件 | 安装难度 | 特点 |
|-----|----------|----------|------|
| **Cursor** | `.cursor/skill.json` | ⭐ 简单 | 官方 skill 格式 |
| **Windsurf** | `.windsurf/rules.json` | ⭐ 简单 | Rules-based |
| **Trea** | `.trea/skill.json` | ⭐ 简单 | 类似 Cursor |
| **Kiro** | `.kiro/skill.json` | ⭐⭐ 中等 | 需要导入 |
| **Antigravity** | `.antigravity/agent.json` | ⭐⭐ 中等 | Agent 工作流 |
| **通用** | `.universal/README.md` | ⭐⭐⭐ 灵活 | 任何工具可用 |

---

## 🔧 各 IDE 安装步骤

### Cursor

```bash
# 1. 复制 skill 文件
mkdir -p ~/.cursor/skills/marketing-writer
cp .cursor/* ~/.cursor/skills/marketing-writer/

# 2. 在 Cursor 中使用
# 打开任意文件，输入：
@marketing-writer 帮我为《产品》生成文案
```

详细说明：[.cursor/README.md](.cursor/README.md)

---

### Windsurf

```bash
# 1. 复制 rules 到项目目录
cp .windsurf/rules.json ./.windsurfrules
# 或全局配置
cp .windsurf/rules.json ~/.config/windsurf/rules/

# 2. 在 Windsurf 中使用
# 直接输入：
帮我写一篇关于《产品》的营销文案
# Windsurf 会自动应用规则
```

详细说明：[.windsurf/README.md](.windsurf/README.md)

---

### Trea

```bash
# 1. 复制 skill 文件
mkdir -p ~/.trea/skills/marketing-writer
cp .trea/* ~/.trea/skills/marketing-writer/

# 2. 在 Trea 中激活
# Settings → Skills → Add Local Skill
```

详细说明：[.trea/README.md](.trea/README.md)

---

### Kiro

```bash
# 1. 复制 skill 文件
cp .kiro/skill.json ~/kiro-skills/

# 2. 在 Kiro 中导入
# Settings → Custom Skills → Import
```

详细说明：[.kiro/README.md](.kiro/README.md)

---

### Antigravity

```bash
# 1. 复制 agent 配置
cp .antigravity/agent.json ~/antigravity/agents/

# 2. 在 Antigravity 中创建 Agent
# Agents → Create New → Import Config
```

详细说明：[.antigravity/README.md](.antigravity/README.md)

---

## 🌍 通用版本（任何 AI 工具）

如果你的 IDE 不在列表中，使用通用版：

### 方法1：System Prompt

将 [`.universal/README.md`](.universal/README.md) 中的 System Prompt 复制到你的 AI 工具中。

适用于：
- ChatGPT (GPTs)
- Claude Projects
- Gemini Gems
- 文心一言、通义千问等国产模型

### 方法2：单次 Prompt

每次使用时复制 Prompt 模板，无需配置。

---

## 🚀 快速测试

安装完成后，用这个指令测试是否正常工作：

```
为《漫画版天机》儿童情商书生成一篇1200字营销文案
```

预期输出应该包含：
- ✅ 五段情绪曲线结构
- ✅ 没有禁用词（净身出户、真正的高手等）
- ✅ 金句可传播

---

## 📝 目录结构

```
marketing-writer/
├── .cursor/          # Cursor Skill
├── .windsurf/        # Windsurf Rules
├── .trea/            # Trea Skill
├── .kiro/            # Kiro Skill
├── .antigravity/     # Antigravity Agent
└── .universal/       # 通用版本
```

---

## ❓ FAQ

**Q: 我的 IDE 不在列表中怎么办？**  
A: 使用 `.universal/` 版本，复制 System Prompt 即可。

**Q: 可以同时安装多个版本吗？**  
A: 可以，各 IDE 的配置互不影响。

**Q: Skill 和通用版有什么区别？**  
A: Skill 提供更结构化的调用方式（如 `@tool`），通用版依赖 Prompt。

**Q: 需要 API Key 吗？**  
A: 不需要！所有版本都让 AI IDE 用自己的模型执行。

---

## 🤝 贡献

如果你为其他 IDE 创建了配置，欢迎提交 PR！
