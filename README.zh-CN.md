# ProjectManagement — 软件项目管理与软件工程 GitHub 模板

> **Template version: 1.0.0** · **Release: December 2026** · [Release notes](docs/releases/v1.0.0.md)

**让下一个软件项目从清晰计划开始，而不是从零散任务和找不到的决策开始。**  
ProjectManagement 是一个可复用、技术栈无关的 GitHub 模板，适用于软件项目管理、软件工程、项目规划与交付、质量保证、安全实践、技术文档以及 AI 辅助软件开发。

它为团队成员和 AI 编码代理提供共同的工作指南，帮助规划任务、记录决策、管理风险，并通过可检查的证据验证交付结果。

**[使用此模板创建项目](https://github.com/behnamdv/ProjectManagement/generate) · [项目入门指南](docs/PROJECT_SETUP.md) · [AI 工程指南](AI_GUIDE.md) · [工程控制矩阵](docs/ENGINEERING_CONTROLS.md)**

## 其他语言

- [English](README.md) · [فارسی](README.fa.md) · [Deutsch](README.de.md) · [Español](README.es.md)

## 强制 AI 项目入门流程\n\n**使用本模板的 AI 工作流程，必须连接能够读取仓库文件的 AI 助手或编码代理。** 开始实现前，代理必须阅读 AI_GUIDE.md 和相关文档，检查仓库，并向项目负责人了解项目目标、用户和所需功能。信息充分后，代理必须根据[项目专属 AI 规则模板](docs/PROJECT_AI_RULES_TEMPLATE.md)在仓库根目录创建完整的 PROJECT_AI_RULES.md。此后，每项实质性工作都必须同时遵循 AI_GUIDE.md 和 PROJECT_AI_RULES.md。本仓库无法从技术上强制外部 AI 服务连接或遵守规则；必须使用支持仓库指令的代理。\n\n## 这个模板解决什么问题？

软件项目中的目标可能散落在聊天记录里，重要决策没有文档，任务责任不清晰，测试和质量证据不一致。AI 工具也可能在缺少项目背景的情况下修改代码。

本仓库提供一个结构化起点，帮助团队回答：

- 我们正在为谁构建什么，目标是什么？
- 项目范围、需求和验收标准是什么？
- 谁负责每项任务和重要决策？
- 为什么选择当前技术栈和软件架构？
- 哪些测试和审查可以证明变更有效？
- 如何管理安全、隐私、数据和软件依赖？
- AI 编码代理需要遵循哪些规则，哪些操作必须由人批准？
- 哪些工作只是计划中，哪些已经实现、测试、验证或正式验收？

目标很简单：**减少不确定性，改善协作，让决策可追踪，让交付更可信。**

## 模板包含哪些内容？

| 领域 | 内容 |
|---|---|
| AI 辅助软件工程 | [AI_GUIDE.md](AI_GUIDE.md) 定义工程、安全、测试、代码审查和真实状态报告规则。 |
| AI 代理入门 | [AGENTS.md](AGENTS.md) 为 AI 编码代理提供入口和权威指令路径。 |
| 项目初始化 | [PROJECT_SETUP.md](docs/PROJECT_SETUP.md) 指导创建并定制新项目。 |
| 技术栈选择 | [STACK_BOOTSTRAP.md](docs/playbooks/STACK_BOOTSTRAP.md) 根据实际需求发现并选择技术。 |
| 技术栈示例 | [STACK_PROFILE_CATALOG.md](docs/playbooks/STACK_PROFILE_CATALOG.md) 提供不同项目类型的可选示例。 |
| 工程治理 | [ENGINEERING_CONTROLS.md](docs/ENGINEERING_CONTROLS.md) 提供控制项、负责人、验证方式和证据的起始矩阵。 |
| 质量与保证 | [QUALITY_ASSURANCE.md](docs/QUALITY_ASSURANCE.md)、[QUALITY_SCORECARD.md](docs/QUALITY_SCORECARD.md) 和 [REPOSITORY_ASSURANCE.md](docs/REPOSITORY_ASSURANCE.md) 说明评估方法、已记录结果及证据限制。 |
| 软件架构决策 | [ARCHITECTURE.md](docs/ARCHITECTURE.md) 和 [ADR 模板](docs/decisions/ADR_TEMPLATE.md) 用于记录架构和重要技术决策。 |
| GitHub 协作 | GitHub Issue、Pull Request 模板以及 [CONTRIBUTING.md](CONTRIBUTING.md)。 |
| 安全 | [SECURITY.md](SECURITY.md) 说明基本的安全漏洞报告流程。 |
| 自动化文档检查 | GitHub Actions 自动执行文档验证和验证器测试。 |

## 如何开始使用？

1. 使用 GitHub 的 [Use this template](https://github.com/behnamdv/ProjectManagement/generate) 创建自己的仓库。
2. Clone 新仓库并阅读主要指南。
3. 明确项目问题、用户、目标、范围、需求、验收标准和风险等级。
4. 根据真实需求选择技术。本模板不会强制指定编程语言或框架。
5. 根据项目实际情况调整文档、负责人和工程控制。
6. 添加并运行适用的测试、安全检查和 CI/CD 流程。
7. 记录真实结果、验证证据、未解决事项和所需审批。

建议从[项目初始化清单](docs/PROJECT_SETUP.md)开始。

## 适合哪些团队？

- 项目经理和交付负责人
- 软件开发人员、工程师和技术负责人
- 初创公司、小型团队和工程组织
- 使用 GitHub Issues、Pull Requests 和 GitHub Actions 的团队
- 使用 AI 编码助手或 AI 编码代理的团队
- 希望改善项目规划、文档、质量、安全和风险管理的个人与团队

## 技术栈无关，可按需定制

这是一个**项目模板和工作指南，不是开箱即用的软件应用**。它不会强制选择编程语言、框架、数据库、云服务商或软件架构。请根据项目需求选择技术，并使用真实证据验证适用的控制项。

模板和清单本身不能证明控制已经实施、测试已经通过或项目获得合规认证。本仓库也不声称所有 GitHub 安全功能都已启用。

## 仓库结构

- `AI_GUIDE.md` — AI 与工程规则
- `AGENTS.md` — AI 编码代理入口
- `docs/PROJECT_SETUP.md` — 新项目初始化清单
- `docs/ENGINEERING_CONTROLS.md` — 工程控制与证据矩阵
- `docs/QUALITY_ASSURANCE.md` — 质量保证方法
- `docs/QUALITY_SCORECARD.md` — 模板质量评估记录
- `docs/REPOSITORY_ASSURANCE.md` — 仓库验证证据与限制
- `docs/ARCHITECTURE.md` — 软件架构文档
- `docs/decisions/ADR_TEMPLATE.md` — 架构决策记录模板
- `docs/playbooks/` — 技术发现与技术栈选择指南
- `.github/` — GitHub 模板和自动化工作流
- `scripts/` — 文档验证工具与测试

## 搜索关键词

软件项目管理模板，GitHub 项目模板，软件工程模板，项目规划，软件交付，工程治理，AI 编码代理，AI 辅助软件开发，质量保证，软件测试，安全软件开发，技术文档，架构决策记录，风险管理，GitHub Actions，技术栈无关模板。

## 贡献与安全

提交更改前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。报告安全问题请遵循 [SECURITY.md](SECURITY.md)，不要在公开 Issue 中发布密钥或敏感漏洞细节。

---

**准备好更清晰地管理项目了吗？** [使用此模板创建你的项目](https://github.com/behnamdv/ProjectManagement/generate)。
