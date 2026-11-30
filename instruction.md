# GitHub 主页维护说明 / GitHub Profile Maintenance Guide

本仓库 `zjin73/zjin73` 是账号主页的 Profile README。修改根目录 `README.md` 并提交到 `main` 后，内容会自动显示在 [GitHub 主页](https://github.com/zjin73)，不需要 GitHub Pages。

This repository is the Profile README for `zjin73`. Changes committed to `README.md` on `main` appear automatically on the [GitHub profile](https://github.com/zjin73). GitHub Pages is not required.

## 1. 页面结构 / Page Structure

当前可见内容按以下顺序排列：

1. **Profile Intro / 个人介绍**：`assets/pixel-intro.svg`。
2. **System View / 系统视图**：`assets/network.svg`。
3. **Repositories / 仓库卡片**：根据 README 配置自动生成。
4. **Contributions / 贡献蛇**：每天自动更新。
5. **Pixel Footer / 像素底栏**：`assets/pixel-footer.svg`。

The visible profile contains the pixel introduction, system diagram, generated repository cards, contribution snake, and pixel footer in that order.

`README.md` 内已加入中英双语 HTML 注释。注释不会显示在主页，但编辑源码时可以看到各模块边界和维护规则。

Bilingual HTML comments in `README.md` identify every module and maintenance boundary. They are visible in source only, not on the profile page.

## 2. 修改顶部介绍 / Editing the Profile Introduction

顶部介绍存放在：

The top introduction is stored in:

```text
assets/pixel-intro.svg
```

当前包含四类信息：

It contains four groups of information:

- `HELLO`：显示名称 / display name
- `FOCUS`：主要兴趣 / primary interests
- `SCOPE`：研究范围 / working scope
- `THEMES`：四个主题单元 / four theme cells

修改文字时，直接在 SVG 中搜索对应英文。保持每行简短，避免超出卡片边界。主题较长时，应同步调整 `font-size`，不要依赖自动换行。

Edit the corresponding text directly in the SVG. Keep each line concise so it stays inside the card. For a long theme, adjust `font-size`; SVG text does not wrap automatically.

该模块包含缓慢扫描光和像素光标动画，并支持 `prefers-reduced-motion`。

The module includes a slow scanning highlight and pixel cursor, with `prefers-reduced-motion` support.

## 3. 选择显示的仓库 / Selecting Repositories

仓库配置直接写在 `README.md`：

Repository selection is configured directly in `README.md`:

```markdown
<!-- REPOSITORY-MODE: FEATURED -->
<!-- FEATURED-REPOSITORIES:START
Motion-Planning
zjin73.github.io
Control-Theory-Slides
Agent-Control-and-Grid
FEATURED-REPOSITORIES:END -->
```

三种模式 / Three modes:

| 模式 / Mode | 中文说明 | English |
|---|---|---|
| `AUTO` | 显示全部符合条件的公开仓库 | Show every eligible public repository |
| `LATEST_4` | 显示最近更新的 4 个仓库 | Show the four most recently updated repositories |
| `FEATURED` | 只显示名单中的仓库，并按名单顺序排列 | Show only listed repositories, in the listed order |

使用 `FEATURED` 时，每行填写一个准确的仓库名称。增删或调整行序后提交即可。

In `FEATURED` mode, enter one exact repository name per line. Add, remove, or reorder lines, then commit the file.

以下内容始终不会显示：

The following repositories are always excluded:

- Profile 仓库自身 / the profile repository itself: `zjin73/zjin73`
- 私有仓库 / private repositories
- Fork
- 已归档仓库 / archived repositories

仓库名错误、不存在或不符合条件时会被跳过，并在 Actions 日志中提示。

Invalid, unavailable, or ineligible names are skipped and reported in the Actions log.

## 4. 自动生成区域 / Generated Region

不要手工修改以下标记之间的内容：

Do not manually edit content between these markers:

```html
<!-- AUTO-REPOSITORIES:START -->
...
<!-- AUTO-REPOSITORIES:END -->
```

该区域由 `scripts/update_repositories.py` 自动重建。每张卡片包含仓库名、Description、主要语言、更新时间和 Star 数；桌面端每行两张，窄屏自动换行。

This block is rebuilt by `scripts/update_repositories.py`. Each pixel card contains the repository name, description, primary language, update date, and star count. Two cards appear per desktop row and wrap on narrow screens.

需要修改卡片文字时，修改对应仓库的 **About → Description**，不要编辑生成的 SVG。

To change card text, edit the repository’s **About → Description** instead of editing a generated SVG.

## 5. 自动更新 / Automatic Updates

仓库同步工作流：

Repository synchronization workflow:

```text
.github/workflows/update-repositories.yml
```

它每小时检查一次。需要立即更新时，进入：

It checks once per hour. To refresh immediately, open:

**Actions → Update repository module → Run workflow**

GitHub 定时任务不是秒级实时，可能存在调度延迟。

GitHub schedules are not real-time and may start with a delay.

## 6. 像素素材 / Pixel Assets

| 文件 / File | 用途 / Purpose |
|---|---|
| `assets/pixel-intro.svg` | 顶部个人介绍 / top profile introduction |
| `assets/network.svg` | 系统闭环图 / closed-loop system diagram |
| `assets/repositories/*.svg` | 自动生成的仓库卡片 / generated repository cards |
| `assets/pixel-divider.svg` | 像素分隔线 / pixel divider |
| `assets/pixel-footer.svg` | 底部像素状态条 / footer status strip |
| `assets/hero-pixel-control.svg` | 备用顶部横幅 / optional hero banner |
| `assets/pixel-header-*.svg` | 备用模块标题 / optional section headers |

动态 SVG 应保留 `prefers-reduced-motion`，以尊重系统的“减少动态效果”设置。

Animated SVG files should retain `prefers-reduced-motion` support.

GitHub 可能缓存 SVG。修改后未立即显示时，可以等待缓存刷新；必要时修改文件名，并同步修改 README 路径。

GitHub may cache SVG files. Wait for the cache to refresh, or rename the file and update its README path when necessary.

## 7. 修改卡片样式 / Editing Card Design

卡片模板位于：

The card template is located in:

```text
scripts/update_repositories.py → card_svg()
```

这里统一控制尺寸、颜色、字体、边框、Description 换行、语言、日期和 Star 的位置。

It controls card dimensions, colors, typography, borders, description wrapping, language, date, and star placement.

不要直接修改 `assets/repositories/*.svg`，下次同步时会被覆盖。

Do not edit `assets/repositories/*.svg` directly; the next synchronization will overwrite those files.

## 8. 贡献蛇 / Contribution Snake

配置文件 / Workflow:

```text
.github/workflows/snake.yml
```

原始贡献蛇生成后，会经过 `scripts/compact_snake.py` 处理：尺寸从约 `880 × 192` 压缩为 `880 × 140`，保持横向宽度并减少纵向占用，同时加入低透明度扫描光和缓慢呼吸的像素状态点。系统启用“减少动态效果”时，附加动画会停止。

After generation, `scripts/compact_snake.py` reduces the snake from roughly `880 × 192` to `880 × 140`, preserving width while reducing vertical space. It also adds a subtle scanning highlight and slowly pulsing status pixels. These extra effects stop when reduced motion is enabled.

生成结果发布到 `output` 分支，每天自动更新。需要立即更新时进入：

Generated SVG files are published to the `output` branch and refreshed daily. To update immediately, open:

**Actions → Generate contribution snake → Run workflow**

不要把贡献蛇 SVG 复制到 `main`。

Do not copy generated snake SVG files into `main`.

## 9. 上传图片 / Uploading Images

普通图片放入 `assets/`，在 README 中使用相对路径：

Store normal images in `assets/` and use relative paths:

```html
<img src="./assets/example.png" width="900" alt="Description" />
```

不要使用本地绝对路径。文件名建议使用小写英文和连字符。

Do not use local absolute paths. Prefer lowercase filenames with hyphens.

## 10. 网页端修改 / Editing on GitHub.com

1. 打开文件并点击铅笔图标。  
   Open the file and click the pencil icon.
2. 修改后使用 **Preview** 检查。  
   Use **Preview** to check the result.
3. 点击 **Commit changes**，提交到 `main`。  
   Click **Commit changes** and commit to `main`.
4. 检查对应 Actions 是否成功。  
   Confirm the related Action completed successfully.
5. 打开 [账号主页](https://github.com/zjin73) 检查实际显示。  
   Open the [profile](https://github.com/zjin73) and verify the rendered result.

提交前确认仓库名准确、模式有效、链接可访问、SVG 路径正确，并保留以下标记：

Before committing, verify repository names, mode, links, and SVG paths, and keep these markers intact:

- `REPOSITORY-MODE`
- `FEATURED-REPOSITORIES:START / END`
- `AUTO-REPOSITORIES:START / END`
