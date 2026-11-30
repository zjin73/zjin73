# GitHub 主页维护说明

本仓库 `zjin73/zjin73` 是账号主页的 Profile README。修改根目录 `README.md` 并提交到 `main` 后，会自动显示在 [GitHub 账号主页](https://github.com/zjin73)，不需要配置 GitHub Pages。

## 当前结构

主页统一采用像素风，并按以下模块排列：

1. 顶部动态横幅。
2. Research Directions：四个研究方向。
3. Repositories：公开资料仓库入口。
4. System View：像素闭环网络图。
5. Contributions：自动更新的贡献蛇。
6. 底部像素状态条。

普通文字负责内容，SVG 只负责模块标题和视觉表达。这样后续更新研究方向或仓库时，不需要修改 SVG。

## 修改研究方向

在 `README.md` 的第一个表格中修改。每个方向使用：

```html
<td width="50%" valign="top">
  <code>05_SHORT_LABEL</code><br/><br/>
  A concise description of the research direction.
</td>
```

目前是两行两列。新增方向时复制完整的 `<td>...</td>`；每个 `<tr>...</tr>` 最多放两个，以保持主页宽度协调。

## 添加或修改仓库

在 Repositories 表格中复制一个仓库单元：

```html
<td width="50%" valign="top">
  <code>REPO_03</code><br/><br/>
  <a href="https://github.com/zjin73/Repository-Name"><b>Repository Name</b></a><br/>
  A concise description of its contents.
</td>
```

仓库改名或删除后，必须同步修改主页链接，避免失效入口。每行建议最多展示两个仓库。

## 像素模块素材

主页正在使用：

- `assets/hero-pixel-control.svg`：顶部动态横幅。
- `assets/pixel-header-research.svg`：研究方向标题。
- `assets/pixel-header-repositories.svg`：仓库标题。
- `assets/pixel-header-system.svg`：系统视角标题。
- `assets/pixel-header-contributions.svg`：贡献记录标题。
- `assets/network.svg`：闭环网络图。
- `assets/pixel-divider.svg`：像素分隔线。
- `assets/pixel-footer.svg`：底部状态条。

模块标题 SVG 只保留编号、标题和状态点，不在其中写正文或重复解释。需要新增模块时，可以复制现有 header SVG，修改编号、标题、主题色和文件名，再在 README 中插入：

```html
<img src="./assets/pixel-header-new-module.svg" width="900" alt="New module" />
```

动态 SVG 应保留 `prefers-reduced-motion` 规则。SVG 更新可能受 GitHub 缓存影响；若长时间未刷新，可修改文件名并同步修改 README 路径。

## 上传图片

图片放入 `assets/`，使用相对路径：

```markdown
![Description](./assets/example.png)
```

或：

```html
<img src="./assets/example.png" width="900" alt="Description" />
```

不要把本地绝对路径写入 README。图片文件名建议使用小写英文和连字符。

## 贡献蛇

配置文件为 `.github/workflows/snake.yml`，生成结果发布到 `output` 分支，每天自动更新。也可以在 **Actions → Generate contribution snake → Run workflow** 手动运行。

README 同时引用浅色和深色版本。动画空白时先检查 Actions 是否成功，不要把自动生成的 SVG 手动复制到 `main`。

## 网页端更新步骤

1. 打开需要修改的文件并点击铅笔图标。
2. 编辑后使用 **Preview** 检查表格、链接和图片。
3. 点击 **Commit changes**，提交到 `main`。
4. 打开 [账号主页](https://github.com/zjin73) 检查实际显示。

提交前确认：链接有效、表格标签成对闭合、SVG 路径正确、模块编号连续、没有重复介绍或无效说明。
