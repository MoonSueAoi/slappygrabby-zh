# Slappy & Grabby · 简体中文版

《Slappy & Grabby》（FFXIV Dalamud 插件，**仅限 18 岁以上使用**）的简体中文版仓库。
在游戏里添加本仓库，即可安装**中文界面**的插件。

## 安装

1. 游戏内输入 `/xlsettings` → **Experimental** → **Custom Plugin Repositories**，粘贴下面地址并点 `+` 添加、保存：

   ```
   https://raw.githubusercontent.com/MoonSueAoi/slappygrabby-zh/main/repo.json
   ```

   打不开时换这个镜像：

   ```
   https://cdn.jsdelivr.net/gh/MoonSueAoi/slappygrabby-zh@main/repo.json
   ```

2. 打开 `/xlplugins`，搜索 **Slappy & Grabby** 并安装。
3. 插件设置命令：`/slappy`。

> 已经装过官方英文版或旧版的：同样添加本仓库后，在 `/xlplugins` 里**卸载再重新安装**一次，即可换成最新汉化版。（插件版本号沿用上游，安装器一般不会弹「有更新」提示。）

## 汉化内容

- 安装器里显示的插件介绍与标语
- `/slappy` 主窗口、设置窗口各页签与说明、首次引导、聊天提示
- RP 道具（饮品单 / 配方 / 原料 / 配料 / 手持操作）、表情与手势、牵引 / 玩具 / 遥控、GPose、手机、快捷栏、配对提示

**没有汉化的地方**：开发者调试窗口（正常游玩看不到）；少数被其他插件当作标识符的英文，例如演员名 `Slappy Actor` 和 `/slappy xxx` 命令。

## 常见问题

- **中文显示成方块/空白？** 汉化版已让英文客户端也加载汉字字形；若仍异常，确认装的是本仓库的版本而不是官方原版。
- **为什么演员名还是 `Slappy Actor`？** 它是给 Glamourer / Penumbra / Customize+ 识别用的玩家名，必须保持英文格式，不是漏翻。
- **上游更新了新版本？** 本仓库的插件清单会自动跟随上游版本号，安装器提示有更新时按提示更新即可。

## 许可与致谢

插件及原始内容归原作者 [CandyAppleUwU / SlappyGrabby](https://github.com/CandyAppleUwU/SlappyGrabby) 所有（GPL-3.0）。本仓库只做简体中文界面，不改动插件功能。仅限 18 岁以上使用，请遵守游戏运营方的服务条款。
