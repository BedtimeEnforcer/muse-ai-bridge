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

## 架构一览

```
你 ──▶ Muse（土豆）──┬─▶ GPT：官方 Muse + 你自己的 ChatGPT 订阅登录
                      ├─▶ DeepSeek：API Key（安全入口录入，按量扣余额）
                      └─▶ Gemini：API Key（安全入口录入，免费层级）
                              │
                              ▼
                    「问 AI」空间：提问/生图、额度与余额、调用记录
```

## 常见问题

**Q：GPT 那条为什么不用 API Key？**
A：ChatGPT Plus 订阅不含 API 额度。用官方 Muse 以订阅身份登录，
消耗的是订阅额度池（与 Codex 共用），不用另外充值。

**Q：我的 key / 登录态会不会被 Muse 看到？**
A：key 通过 Muse 安全入口录入，脚本只拿到动态凭据代理，代码里没有明文；
GPT 登录态存在你自己机器的私有目录，任何人拿到它等于拿到你的账号，不要分享。

**Q：问题会发到哪里？**
A：发给对应厂商（OpenAI / DeepSeek / Google）。敏感材料不要发，
密码、密钥、令牌永远不要进问题。

**Q：额度用完了怎么办？**
A：GPT 看空间里的 5 小时 / 7 天窗口重置时间；DeepSeek 看余额；
Gemini 免费层级有速率限制，429 就等一等或换一家问。

## English summary

muse-ai-bridge connects your Muse agent to three external AI brains —
GPT (via the official Muse signed in with your own ChatGPT subscription),
DeepSeek, and Gemini (API keys entered through Muse's secure entry) — plus a
「问 AI」 space app for asking questions, generating images, and tracking
quota, balance, and every call. No API keys or credentials are included.
