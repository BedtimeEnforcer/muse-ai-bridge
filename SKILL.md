---
name: muse-ai-bridge
description: 问 AI：用自己的 ChatGPT 订阅咨询 GPT/生图，及 DeepSeek、Gemini API 问答，并同步「问 AI」空间应用。复杂问题取第二意见时用。
---

# 问 AI

三个外部通道，统一规矩：只传本次问题 + 必要非敏感背景；禁传密码/密钥/令牌/整段历史；
失败如实报告、不自动重试、不擅自换通道冒充；控制频率，别浪费额度。

## 1. GPT（自己的 ChatGPT 订阅）

原理：官方 Muse 支持用 ChatGPT 账号登录，消耗订阅额度池（与 Codex 共用），
不需要 OpenAI API key。生图也走这条。

步骤（用户本人操作登录，Muse 不要经手密码/验证码）：

1. 安装官方 Muse（隔离目录安装，避免污染系统版本）：
   `npm install --prefix ~/.local/share/muse-ai-bridge/cli @openai/codex@<最新稳定版>`
2. 用户本人完成设备登录：`codex login`（浏览器里登自己的 ChatGPT）。
   登录态存在本机，**等同账号凭据，禁止分享/提交 Git**。
3. 程序用 `scripts/muse_gpt.py`（ask/draw/quota/space），它已处理好工具禁用与额度解析。
   手动调用 Codex 时同样要关掉不需要的工具（纯问答）：`--sandbox read-only`、禁用 shell/apps/plugins、
   `-c web_search="disabled"`，避免模型乱跑命令或把问题发去搜索引擎。
4. 思考强度不固定：简单问题默认；审稿/复杂分析加 `-c model_reasoning_effort="medium|high"`。
5. 额度查询：Codex 会话事件里带 rate limit 窗口（5 小时 / 7 天用量与重置时间），
   解析后同步到空间状态卡。没额度时如实告诉用户，不要硬重试。

注意：模型名以你账号实际可用为准（`codex` 探针确认），不要照抄别人的模型名。

## 2. DeepSeek（API）

1. 在 DeepSeek 开放平台创建 API key，**通过 Muse 安全入口录入**（custom connector，
   host `api.deepseek.com`，Bearer 方式），key 不进聊天、不进文件。
2. 调用：`python3 scripts/deepseek.py ask`（问题走 stdin），
   `balance` 查余额，`models` 看模型。默认 `deepseek-flash`，旗舰 `deepseek-v4-pro`。
3. 按量扣余额，调用前心里有数；内容会发给 DeepSeek，敏感材料不用。

## 3. Gemini（API，免费层级）

1. 在 Google AI Studio 创建免费层级 key，同样经安全入口录入
   （host `generativelanguage.googleapis.com`，`x-goog-api-key` 头）。
2. 调用：`python3 scripts/gemini.py generate <model> "<prompt>"`，`models` 列模型。
3. 免费层级额度小、热门模型常 503 拥挤：重试一次，仍失败就如实报告；
   有些新模型免费额度为 0（429 且 limit: 0），换回有额度的模型。
4. 内容会发给 Google，敏感材料不用。

## 4. 「问 AI」空间应用

按 `space/SPACE-GUIDE.md` 搭建。要点：

- 每次调用（含失败）后把记录同步进空间：provider、问题、答案、模型、token、耗时。
- 同步是整表替换时，必须传全部 provider 的完整行合并后再同步，
  只传一部分会把其他记录冲掉。
- 空间内直接调用：提交时服务端立即派发执行任务（写清空间 slug、领取为第一步、
  回填带 invocation_id），另加每小时兜底检查遗漏；已完成请求自动归档进记录列表。
