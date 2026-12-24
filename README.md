# Slappy & Grabby · 简体中文插件库

《Slappy & Grabby》（FFXIV Dalamud 插件，18+）的**简体中文仓库清单**。仓库里条目、版本号、下载链接跟着上游走，只把展示文本（标语 / 介绍 / 标签）汉化。

## 使用

在游戏里添加下面的仓库地址（把 `<用户名>`、`<仓库名>` 换成你自己的）：

```
https://raw.githubusercontent.com/<用户名>/<仓库名>/main/repo.json
```

或启用 GitHub Pages 后：

```
https://<用户名>.github.io/<仓库名>/repo.json
```

步骤：`/xlsettings` → Experimental → Custom Plugin Repositories → 粘贴地址 → `+` → 保存 → `/xlplugins` 搜索 **Slappy & Grabby**。

若 `src/zh_download_url.txt` 里已填汉化版 zip 的直链，装到的就是**中文界面**的汉化版；否则装到的是作者官方原版（英文界面）。

## 仓库结构

| 路径 | 作用 |
| --- | --- |
| `repo.json` | 生成的仓库清单（不要手改，由脚本生成） |
| `index.html` | 落地页（GitHub Pages 用）：自动显示当前仓库地址 + 复制按钮 + 安装步骤 |
| `src/zh_overlay.json` | 中文文案：`Punchline` / `Description` / `Tags` / `Name` |
| `src/build_repo.py` | 拉上游 `repo.json` → 套上中文文案 → 写 `repo.json`，并校验版本/API 等级/下载链接没被动过 |
| `src/zh_download_url.txt` | 可选：自己托管的汉化版 zip 直链（见文件注释） |
| `src/upstream_repo.json` | 上游 `repo.json` 最近一次缓存（离线生成用） |
| `.github/workflows/sync.yml` | 每天自动同步上游：重跑 `build_repo.py`，有变化就提交 |

## 维护

```bash
# 同步上游（GitHub Actions 每天自动跑，也可以本地手动）
python src/build_repo.py

# 只改文案：编辑 src/zh_overlay.json 后重跑上面命令
```

## 许可与致谢

清单内容与插件本身归原作者 [CandyAppleUwU / SlappyGrabby](https://github.com/CandyAppleUwU/SlappyGrabby) 所有（GPL-3.0）。本仓库只做展示文本的简体中文化，仅限 18 岁以上使用，请遵守游戏运营方的服务条款。
