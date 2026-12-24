# EGO Lite 与 ego-browser 技能前置安装

> boss-job-apply 的网页操作固定走 `ego-browser` 技能和 EGO Lite 浏览器。首次使用本技能前，必须先完成本文件的浏览器依赖与技能装载；浏览器通道不可用时，先停手排查，不要改用内置浏览器、无头浏览器或远程云主机 Profile。

## 1. 下载并安装 EGO Lite

官网下载页：<https://lite.ego.app/>

1. 按当前操作系统下载安装包并安装 EGO Lite。
2. 首次打开 EGO Lite，完成初始化引导：导入既有浏览器数据（如需要）、同意默认设置，等待应用把 `ego-browser` 命令注册到 PATH。
3. 不要在这个新浏览器 Profile 里登录与 BOSS 求职无关的账号；BOSS 登录态由本人扫码完成。

## 2. 在 AI 编程工具中装载 ego-browser 技能

`ego-browser` 是独立技能，与 `boss-job-apply` 放在同一宿主工具的技能目录下即可；保持整目录原样，文件夹名固定为 `ego-browser`。

| 宿主工具 | 常见放置位置 |
| --- | --- |
| 豆包工作区（✅ 已实测） | `.user_skills/ego-browser/`（与 `.user_skills/boss-job-apply/` 平级） |
| Claude Code | `~/.claude/skills/ego-browser/` |
| Cursor / Windsurf / 其他自研 Agent | 按宿主官方技能/规则目录约定加载；技能内 `SKILL.md` 为入口，相对引用不能拆散 |

刷新或重启宿主工具后，在对话中能触发/调用 `ego-browser` 技能即表示装载成功。

## 3. 就绪校验

在宿主终端或 `ego-browser` 可执行环境中依次校验：

```powershell
ego-browser skill
```

```powershell
ego-browser nodejs -e "console.log('ego-browser ready')"
```

- 第一条命令应输出当前 EGO Lite 版本对应的浏览器使用指南，并以技能指南结束；
- 第二条命令必须打印 `ego-browser ready`。

如果提示 `ego-browser` 不是命令：

1. 确认 EGO Lite 已完成首次启动引导；
2. 重新打开终端/重启 AI 编程工具，让新 PATH 生效；
3. 仍不可用时，按官网下载页重装或修复 EGO Lite，再回到本文件第 3 节校验。

## 4. BOSS 会话使用规则

- boss-job-apply 只复用 EGO Lite 中已经登录 BOSS 的 Profile；
- 登录失效、扫码、滑块、设备验证一律交本人接管，不绕过、不换账号；
- 不并发多标签、不切换到未登录的浏览器 Profile；
- 后续流程按 `boss-job-apply` 的 SKILL.md 与风控规则执行。
