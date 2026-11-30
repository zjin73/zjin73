<!--
===============================================================================
[ZH] zjin73 GitHub Profile README
本文件控制 https://github.com/zjin73 的主页展示。可见内容采用像素风。
请优先修改下方配置和素材路径，不要直接修改自动生成区域。

[EN] zjin73 GitHub Profile README
This file controls the profile shown at https://github.com/zjin73.
The visible content uses a pixel-art style. Edit the settings and asset paths
below; do not manually edit generated sections.
===============================================================================
-->

<!--
===============================================================================
MODULE 00 — PROFILE INTRO / 个人介绍
[ZH] 可见的像素终端式介绍。文字、主题和动画均在 assets/pixel-intro.svg 中。
     如需改研究主题，请修改该 SVG 中 HELLO、FOCUS、SCOPE、THEMES 对应文字。
[EN] Visible pixel-terminal introduction. Text, themes, and animation are stored
     in assets/pixel-intro.svg. Edit the HELLO, FOCUS, SCOPE, and THEMES labels
     in that SVG when updating the profile.
===============================================================================
-->
<div align="center">
  <img src="./assets/pixel-intro.svg" width="900" alt="Hi, I’m hengzi. Control theory and applied mathematics." />
  <img src="./assets/pixel-divider.svg" width="900" alt="" />
</div>

<!-- <div align="center">
  <img src="./assets/hero-pixel-control.svg" width="900" alt="Control, learning, and autonomous systems" />
  <img src="./assets/pixel-divider.svg" width="900" alt="" />
  <img src="./assets/pixel-header-repositories.svg" width="900" alt="Repositories" />
</div> -->



<!--
===============================================================================
MODULE 01 — SYSTEM VIEW / 系统视图
[ZH] network.svg 是可见的闭环系统图。需要修改节点、连线或文字时编辑该 SVG。
[EN] network.svg is the visible closed-loop diagram. Edit that SVG to change
nodes, links, labels, colors, or animation.
===============================================================================
-->
<div align="center">
  <img src="./assets/pixel-divider.svg" width="900" alt="" />
  <!-- <img src="./assets/pixel-header-system.svg" width="900" alt="System view" /> -->
  <br/>
  <img src="./assets/network.svg" width="900" alt="Pixel network illustrating models, decisions, control, and feedback" />
  <img src="./assets/pixel-divider.svg" width="900" alt="" />
  <!-- <img src="./assets/pixel-header-contributions.svg" width="900" alt="Contributions" /> -->
  <br/>
<!--
===============================================================================
MODULE 02 — REPOSITORIES / 仓库模块
[ZH] 只修改下面的模式和 FEATURED 名单：
     AUTO      = 显示全部符合条件的公开仓库
     LATEST_4  = 显示最近更新的 4 个仓库
     FEATURED  = 仅显示名单中的仓库，并按名单顺序排列
     FEATURED 模式下，每行填写一个准确的仓库名。

[EN] Edit only the mode and FEATURED list below:
     AUTO      = show every eligible public repository
     LATEST_4  = show the four most recently updated repositories
     FEATURED  = show only listed repositories, in the listed order
     In FEATURED mode, enter one exact repository name per line.
===============================================================================
-->
<!-- REPOSITORY-MODE: FEATURED -->
<!-- FEATURED-REPOSITORIES:START
Motion-Planning
zjin73.github.io
Control-Theory-Slides
Agent-Control-and-Grid
FEATURED-REPOSITORIES:END -->

  <!--
  [ZH] 自动生成区域开始。不要手工修改 START 与 END 之间的内容；
       GitHub Actions 每小时根据上方设置重建像素卡片。
  [EN] Generated region starts below. Do not manually edit content between
       START and END; GitHub Actions rebuilds the pixel cards every hour.
  -->
  <!-- AUTO-REPOSITORIES:START -->
<p align="center">
  
  <a href="https://github.com/zjin73/Motion-Planning"><img src="./assets/repositories/motion-planning.svg" width="405" alt="Motion-Planning" /></a>
  <a href="https://github.com/zjin73/zjin73.github.io"><img src="./assets/repositories/zjin73-github-io.svg" width="405" alt="zjin73.github.io" /></a>
</p>
<p align="center">
  <a href="https://github.com/zjin73/Control-Theory-Slides"><img src="./assets/repositories/control-theory-slides.svg" width="405" alt="Control-Theory-Slides" /></a>
  <a href="https://github.com/zjin73/Agent-Control-and-Grid"><img src="./assets/repositories/agent-control-and-grid.svg" width="405" alt="Agent-Control-and-Grid" /></a>
</p>
<!-- AUTO-REPOSITORIES:END -->
  <!--
  [ZH] 自动生成区域结束。需要修改卡片样式时编辑 scripts/update_repositories.py。
  [EN] End of generated region. Edit scripts/update_repositories.py to change
       the card design.
  -->

  <!--
  ============================================================================
  MODULE 03 — CONTRIBUTIONS / 贡献动画
  [ZH] 贡献蛇由 .github/workflows/snake.yml 每天生成到 output 分支。
       不要把生成的 SVG 复制到 main 分支。
  [EN] The contribution snake is generated daily by
       .github/workflows/snake.yml and published to the output branch.
       Do not copy the generated SVG files into main.
  ============================================================================
  -->
  <picture>
    <img src="./assets/pixel-divider.svg" width="900" alt="" />
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake.svg" />
    <img src="https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake.svg" alt="Animated GitHub contribution snake" />
  </picture>
  <br/>
  <!--
  [ZH] 页面底部像素状态条。修改时编辑 assets/pixel-footer.svg。
  [EN] Pixel status strip at the bottom. Edit assets/pixel-footer.svg to change it.
  -->
  <img src="./assets/pixel-footer.svg" width="900" alt="" />
</div>
