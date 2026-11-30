# GitHub 主页维护说明

本仓库 `zjin73/zjin73` 是账号 `zjin73` 的 Profile README。修改根目录 `README.md` 并提交到 `main` 后，内容会自动显示在 [GitHub 账号主页](https://github.com/zjin73)，不需要配置 GitHub Pages。

## README 结构

- 顶部：动态横幅、名称 `hengzi`、研究定位和四个主题徽章。
- Research directions：研究兴趣与方法方向，不表示已取得的成果。
- Repositories：当前公开资料库入口。
- Working view：对各研究方向之间关系的简要说明。
- Contributions：自动更新的 GitHub 贡献蛇。

## 修改研究方向

在 `## Research directions` 下编辑列表。每项建议保持以下格式：

```markdown
- **Direction name** — A concise description of the problems or methods.
```

只写真实的研究兴趣、正在整理的方向或已确认内容，不添加未经确认的成果和身份信息。

## 添加或修改仓库

在 `## Repositories` 的表格中新增一行：

```markdown
| [Repository name](https://github.com/zjin73/Repository-Name) | A concise description of its contents. |
```

仓库改名后，要同步修改链接和显示名称。删除仓库时，也应删除对应表格行，避免留下失效入口。

## 修改主题徽章

顶部徽章使用 shields.io 图片链接。徽章文字中的空格用下划线，连字符通常写成 `--`，特殊符号需要 URL 编码。保持 3–5 个主题即可，避免重复罗列关键词。

示例：

```html
<img src="https://img.shields.io/badge/Topic-Keyword-1f6f8b?style=flat-square" alt="Topic: Keyword" />
```

## 图片和动态横幅

图片统一放在 `assets/`，README 使用相对路径：

```markdown
![Description](./assets/example.png)
```

当前使用的主要文件：

- `assets/hero-pixel-control.svg`：顶部动态横幅。
- `assets/pixel-divider.svg`：分隔线。
- `assets/network.svg`：闭环网络示意图。

SVG 修改后可能受 GitHub 缓存影响。若未立即更新，可以稍等，或修改文件名并同步更改 README 路径。动态 SVG 应保留 `prefers-reduced-motion` 规则，以尊重系统的“减少动态效果”设置。

## 贡献蛇

工作流位于 `.github/workflows/snake.yml`，生成结果发布到 `output` 分支。它会在工作流文件首次提交时运行，此后每天自动更新，也可以在仓库的 **Actions → Generate contribution snake → Run workflow** 中手动运行。

README 同时提供浅色和深色版本，浏览器会根据 GitHub 主题选择。若动画暂时空白，先到 Actions 检查首次工作流是否完成；不要把生成的 SVG 手动复制到 `main` 分支。

## 网页端更新步骤

1. 打开需要修改的文件。
2. 点击右上角铅笔图标。
3. 编辑后切换到 **Preview** 检查表格、链接和图片。
4. 点击 **Commit changes**，提交到 `main`。
5. 打开 [账号主页](https://github.com/zjin73) 检查最终效果。

提交前重点确认：链接可访问、表格竖线完整、HTML 标签成对闭合、图片路径与文件名完全一致。
