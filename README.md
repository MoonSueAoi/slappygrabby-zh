# Slappy & Grabby · 简体中文插件库

《Slappy & Grabby》（FFXIV Dalamud 插件，**仅限 18+**）的简体中文版仓库。

这个仓库同时做两件事：

1. **仓库清单汉化**：`repo.json` 里的标语、介绍、标签是中文；版本号、`InternalName`、API 等级随上游自动同步。
2. **插件本体汉化**：Release 里提供由公开源码重新编译的汉化版 zip，装进游戏后插件界面就是中文。当前汉化版基于上游 **0.1.1885**。

## 在游戏里安装

1. 游戏内输入 `/xlsettings`，切到 **Experimental**，在 **Custom Plugin Repositories** 里粘贴：

   ```
   https://raw.githubusercontent.com/MoonSueAoi/slappygrabby-zh/main/repo.json
   ```

   （国内 raw 打不开时可用镜像 `https://cdn.jsdelivr.net/gh/MoonSueAoi/slappygrabby-zh@main/repo.json`，或 Pages 地址 `https://moonsueaoi.github.io/slappygrabby-zh/repo.json`）

2. 点 `+` 添加并保存，打开 `/xlplugins`，搜索 **Slappy & Grabby** 安装。
   装到的就是汉化版（`releases/download/zh-0.1.1885/SlappyGrabby_zh_0.1.1885.zip`），不是官方英文原版。

3. 插件设置命令：`/slappy`。

> 已经装过官方原版的：同样添加本仓库后，在 `/xlplugins` 里更新/重装一次即可切到汉化版。

## 汉化范围（当前版本 v0.1.1885）

已翻译 **695 条**界面文本（编译后 DLL 内含 675 条中文字符串）：

| 已汉化 | 内容 |
| --- | --- |
| `/slappy` 主窗口 | 动作瓦片、区块标题、按键说明、布局编辑、DPS 标签 |
| 设置窗口 | 所有页签、按钮、各页（抓取 / 牵手 / 同意 / 脱衣 / DPS / 玩具 / 音效 / 统计等）的滑块与说明 |
| 设置目录 | 14 个页面名、分组名、全部设置项的标题与描述（搜索关键词保留英文） |
| 首次引导 | 全部文字 |
| 聊天 / 命令反馈 | `[Slappy & Grabby] …` 提示与错误消息 |

**仍是英文的部分**：牵引用具 / 玩具 / 手势 / 快捷栏 / 手机界面 / 各类请求弹窗 / 预设面板，以及开发调试窗口。
另外英文客户端原本不加载汉字字形（插件自建字体图集只在日文、中文客户端含 0x4E00–0x9FFF），汉化版已强制加载，所以任何客户端都能正常显示中文。

## 版本与更新

- 清单里的版本号、介绍由 GitHub Actions（`.github/workflows/sync.yml`）每天从上游同步一次，也可以手动跑。
- **插件本体**需要在本地重编后发布新 Release：`src\build.ps1` → 建新 Release（tag `zh-<版本>`，zip 名带版本号）→ 把 `src\zh_download_url.txt` 改成新直链 → `python src\build_repo.py` 提交推送。
- 上游发新版后，在你发新汉化版之前，插件安装器里显示的「有更新」会指向旧汉化包；这是预期行为，等新 Release 即可。

## 仓库结构

| 路径 | 作用 |
| --- | --- |
| `repo.json` | 生成的仓库清单，**不要手改** |
| `index.html` | 落地页（GitHub Pages）：自动显示当前仓库地址、复制按钮、安装步骤 |
| `src/zh_overlay.json` | 清单的中文文案：标语 / 介绍 / 标签 / 名称 |
| `src/build_repo.py` | 拉上游 `repo.json` → 套中文文案 → 写 `repo.json`，并校验版本号、内部名、API 等级没被动过 |
| `src/zh_download_url.txt` | 汉化版 zip 直链（当前指向 Release `zh-0.1.1885`） |
| `src/upstream_repo.json` | 上游 `repo.json` 最近一次缓存 |
| `.github/workflows/sync.yml` | 每日同步上游清单 |

## 许可与致谢

插件与清单内容归原作者 [CandyAppleUwU / SlappyGrabby](https://github.com/CandyAppleUwU/SlappyGrabby) 所有（GPL-3.0）。本仓库只做简体中文化（源码公开构建，未改动插件功能），仅限 18 岁以上使用，请遵守游戏运营方的服务条款。
