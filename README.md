# ChatGPT 橙皮书

> 一本写给开发者、独立开发者和 AI 工具重度用户的 ChatGPT 智能体与 Codex 非官方开源指南。

作者 X/Twitter：

- [@Vinkyu567](https://x.com/Vinkyu567)
- [@bozhou_ai](https://x.com/bozhou_ai)

## 这是什么

《ChatGPT 橙皮书》是一份围绕 ChatGPT Work、Codex 及相关实际使用场景整理的中文指南，目标是帮助读者把智能体能力放进真实工作与软件项目中使用。

它不是 OpenAI 官方文档，也不代表官方产品承诺；书中内容主要基于公开能力、实际界面和实战案例整理，适合作为上手路线、工作流参考和案例材料阅读。

## 阅读入口

- [在线阅读](https://bozhoudev.github.io/codex-orange-book/)
- [完整 Markdown 原稿](./ChatGPT橙皮书.md)
- [下载 PDF](https://raw.githubusercontent.com/bozhouDev/codex-orange-book/main/ChatGPT%E6%A9%99%E7%9A%AE%E4%B9%A6.pdf)
- [预览 PDF](./ChatGPT橙皮书.preview.pdf)

## 内容包括

- Codex 的基础认知：它和 ChatGPT、Cursor 等工具的区别。
- 安装、配置与环境准备：Codex App、CLI、IDE Extension、Web / Cloud 等入口。
- 核心能力拆解：Work、Sites、自动化、插件、Skill、MCP、Git / GitHub 工作流、云端运行、记忆系统和 Chrome 扩展。
- 标准工作流：从需求拆解、计划、实现、验证到交付的完整链路。
- 实战案例：用 Codex 制作前端页面、优化功能、搭建管理后台、生成 PPT 和宣传视频。
- 扩展附录：第三方模型接入等非官方玩法记录。

## 仓库结构

```text
.
├── ChatGPT橙皮书.md            # 完整 Markdown 正文
├── ChatGPT橙皮书.pdf           # 完整 PDF
├── ChatGPT橙皮书.preview.pdf   # 便于 GitHub 预览的 PDF
├── index.html                  # PDF 在线阅读器
├── book.html                   # PDF 排版与导出的中间页面
├── cover.html                  # 封面页面
├── assets/images/              # 正文配图
├── site/                       # 可直接部署的完整静态网站
└── tools/                      # PDF、静态网站构建与检查脚本
```

其中 `site/index.html` 是同步完整正文后的静态网站入口；根目录的 `index.html` 主要用于在线打开 PDF。

## 说明

Codex 更新很快，安装方式、模型名称、额度、入口位置和命令参数都可能变化。涉及具体功能、价格和账号能力时，请以 OpenAI 官方文档、Codex 当前版本和你账号实际显示为准。

## License

本项目采用 [MIT License](./LICENSE) 开源。

## 赞助支持 · Sponsor

<p>
  <a href="https://www.runninghub.ai/call-api?source=github" target="_blank" rel="noopener noreferrer">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/sponsors/runninghub-logo-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="./assets/sponsors/runninghub-logo-light.svg">
      <img alt="RunningHub API" src="./assets/sponsors/runninghub-logo-light.svg" width="240">
    </picture>
  </a>
</p>

**RUNNINGHUB API** — Access **400+ leading AI models** via API (Seedance, Kling, MiniMax, Nano Banana, Veo, and more) at highly competitive prices. High-Concurrency Support · Free API Testing · End-to-End Encryption.

👉 [**Test the API for Free →**](https://www.runninghub.ai/call-api?source=github)

- **Seedance 满血版 API 接入全网骨折价**，在线工具低至 **0.21 元/秒**，节省 **60%-80%** 成本！
- 超稳定高并发高折扣，随用随充按需弹性付费，不捆绑不排队不抽卡
- 无限画布、ComfyUI、Agent 等在线工具从剧本到成片全链路制作
- 一站式接入 LLM API、多模态 API、工作流 API、AI 应用
- **400+ 主流模型**（支持国际版权限），**8000+ 版本**任选
- 数千家企业信赖，**500 万** C 端月活验证

RunningHub 折扣获取与免费测试联系：`zhenyuedong@haima.me`

> 本项目由 [RunningHub](https://www.runninghub.ai/call-api?source=github) 提供支持 · 单一接口直连 400+ 主流大模型 · [免费测试](https://www.runninghub.ai/call-api?source=github)
