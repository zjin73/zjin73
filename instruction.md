# GitHub 主页维护说明

本仓库 `zjin73/zjin73` 是账号主页的 Profile README。修改根目录 `README.md` 并提交到 `main` 后，会自动显示在 [GitHub 账号主页](https://github.com/zjin73)，不需要配置 GitHub Pages。

## 当前结构

主页统一采用像素风，并分为三个模块：

1. Repositories：自动生成的公开仓库像素卡片。
2. System View：像素闭环网络图。
3. Contributions：自动更新的贡献蛇。

顶部只保留动态像素横幅，不再重复显示名称、副标题、介绍或研究方向。

## Repositories 自动更新

## 在 README.md 中选择显示的仓库

仓库选择直接写在 `README.md`，位于自动生成区域之前。当前配置为：

```markdown
<!-- REPOSITORY-MODE: FEATURED -->
<!-- FEATURED-REPOSITORIES:START
Motion-Planning
zjin73.github.io
Control-Theory-Slides
Agent-Control-and-Grid
FEATURED-REPOSITORIES:END -->
```

支持三种模式：

- `AUTO`：显示全部符合条件的公开仓库。
- `LATEST_4`：只显示最近更新的 4 个仓库。
- `FEATURED`：只显示名单中的仓库，并严格按照名单顺序排列。

手动选择时，将第一行设为：

```markdown
<!-- REPOSITORY-MODE: FEATURED -->
```

然后在 `FEATURED-REPOSITORIES` 区块中每行填写一个准确的仓库名称。增删或调整行的顺序后提交，自动任务会更新卡片。仓库名称写错、仓库不存在或不符合公开条件时，该项会被跳过。

不要删除 `REPOSITORY-MODE`、`FEATURED-REPOSITORIES` 或 `AUTO-REPOSITORIES` 标记。


仓库卡片由以下文件维护：

- `scripts/update_repositories.py`：读取公开仓库并生成像素卡片。
- `.github/workflows/update-repositories.yml`：每小时执行一次检查。
- `assets/repositories/`：自动生成的仓库卡片。
- `README.md` 中的 `AUTO-REPOSITORIES` 区域：自动生成的卡片入口。

系统先读取账号 `zjin73` 的公开仓库，再按照 README 中选择的模式筛选。以下仓库始终排除：

- Profile 仓库 `zjin73/zjin73` 本身；
- 私有仓库；
- Fork；
- 已归档仓库。

每张卡片自动显示仓库名、Description、主要语言、更新时间和 Star 数。卡片两张一行，点击整张卡片即可进入对应仓库。

GitHub 的定时任务不是秒级实时。正常情况下每小时检查一次；需要立即刷新时，进入：

**Actions → Update repository module → Run workflow**

不要手工修改以下标记之间的内容，否则下一次运行会覆盖：

```html
<!-- AUTO-REPOSITORIES:START -->
...
<!-- AUTO-REPOSITORIES:END -->
```

如需修改仓库卡片文字，应直接修改对应仓库首页右侧的 **About → Description**，然后运行同步任务。

## 像素素材

主页正在使用：

- `assets/hero-pixel-control.svg`：顶部动态横幅。
- `assets/pixel-header-repositories.svg`：仓库模块标题。
- `assets/pixel-header-system.svg`：系统视角标题。
- `assets/pixel-header-contributions.svg`：贡献记录标题。
- `assets/repositories/*.svg`：自动生成的仓库像素卡片。
- `assets/network.svg`：闭环网络图。
- `assets/pixel-divider.svg`：像素分隔线。
- `assets/pixel-footer.svg`：底部状态条。

模块标题 SVG 只保留编号、标题和状态点。不要在 SVG 中重复加入正文、状态口号或维护说明。

动态 SVG 应保留 `prefers-reduced-motion` 规则。SVG 更新可能受 GitHub 缓存影响；若没有立即刷新，可以稍等，或修改文件名并同步修改 README 路径。

## 修改仓库卡片样式

卡片样式在 `scripts/update_repositories.py` 的 `card_svg()` 中统一定义，包括：

- 卡片尺寸与背景；
- 像素边框；
- 字体与字号；
- 模块颜色；
- Description 换行长度；
- 更新时间、语言和 Star 的位置。

修改脚本并提交后，自动任务会重新生成全部卡片。不要直接逐个修改 `assets/repositories/*.svg`，因为下一次同步会覆盖。

## 上传其他图片

普通图片放入 `assets/`，使用相对路径：

```html
<img src="./assets/example.png" width="900" alt="Description" />
```

不要把本地绝对路径写入 README。文件名建议使用小写英文和连字符。

## 贡献蛇

配置文件为 `.github/workflows/snake.yml`，生成结果发布到 `output` 分支，每天自动更新。也可以在 **Actions → Generate contribution snake → Run workflow** 手动运行。

## 网页端更新步骤

1. 打开需要修改的文件并点击铅笔图标。
2. 编辑后使用 **Preview** 检查图片和链接。
3. 点击 **Commit changes**，提交到 `main`。
4. 打开 [账号主页](https://github.com/zjin73) 检查实际显示。
5. 涉及自动仓库模块时，检查 Actions 是否运行成功。

提交前确认：仓库名准确、选择模式有效、链接可访问、SVG 路径正确，以及三个自动配置标记均未删除。
