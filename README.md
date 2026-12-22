# 问 AI · muse-ai-bridge

给你的 Muse 接上三个外部 AI 大脑：**GPT（用你自己的 ChatGPT 订阅）、DeepSeek、Gemini**，
再配一个「问 AI」空间应用：能直接提问/生图、看额度与余额、查每一次调用记录。

> 本仓库不含任何 API key、登录态或个人数据。所有凭据都由你自己通过 Muse 的安全入口录入，
> 只存在你自己的安全存储里，代码里只有占位符。

## 能做什么

- **问 GPT**：通过官方 Muse 登录你自己的 ChatGPT 订阅（Plus/Pro），文字问答 + 生图，
  不用单独买 OpenAI API。注意 ChatGPT 与 Codex 共用同一个额度池。
- **问 DeepSeek**：官方 API，默认 `deepseek-flash`，按量扣余额，可查余额。
- **问 Gemini**：Google AI Studio 免费层级 API key，长文档/交叉检查用。
- **「问 AI」空间**：三合一状态卡（GPT 额度 / DeepSeek 余额 / Gemini 层级）、
  直接调用（提交即自动执行）、调用记录（provider 徽标、token、耗时、完整问答）。

## 安全须知（先看这段）

1. **key 永远不要写进代码、仓库、聊天记录。** 用 Muse 的安全入口（Secure Vault）录入，
   脚本通过连接器的凭据代理拿到的是一个临时替身（surrogate），真实 key 不进文件。
2. ChatGPT 登录态文件等同于你的账号，**不要分享、不要提交到 Git**（`.gitignore` 已默认忽略）。
3. 发给外部 AI 的内容会离开你的 Muse：不要传密码、密钥、身份证件、整段私人对话。
4. 发布你自己的改版前，逐文件搜一遍 `sk-`、`api_key`、`token`、邮箱、绝对路径。

## 安装

把 `SKILL.md` 放到你的 Muse 自定义技能目录（`~/workspace/custom-skills/muse-ai-bridge/`），
然后按 SKILL.md 里的步骤逐个接通三个通道，最后按 `space/SPACE-GUIDE.md` 建空间应用。

## 目录

- `SKILL.md` —— 技能本体（给 Muse 读的操作手册）
- `scripts/muse_gpt.py` —— GPT 通道程序（ask/draw/quota/space，登录态在本机）
- `scripts/deepseek.py` —— DeepSeek 调用脚本（凭据走连接器代理，无 key）
- `scripts/gemini.py` —— Gemini 调用脚本（同上）
- `space/SPACE-GUIDE.md` —— 「问 AI」空间应用搭建说明

## 许可

MIT。GPT 通道使用的是 OpenAI 官方 Muse 与你自己的订阅，请遵守 OpenAI 的使用条款；
DeepSeek / Gemini 请遵守各自的 API 条款与免费层级限制。
