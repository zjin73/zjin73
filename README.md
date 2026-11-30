&lt;!--
===============================================================================
[ZH] zjin73 GitHub Profile README
本文件控制 https://github.com/zjin73 的主页展示。可见内容采用像素风。
请优先修改下方配置和素材路径，不要直接修改自动生成区域。

[EN] zjin73 GitHub Profile README
This file controls the profile shown at https://github.com/zjin73.
The visible content uses a pixel-art style. Edit the settings and asset paths
below; do not manually edit generated sections.
===============================================================================
--&gt;

&lt;!--
===============================================================================
MODULE 00 — PROFILE INTRO / 个人介绍
[ZH] 可见的像素终端式介绍。文字、主题和动画均在 assets/pixel-intro.svg 中。
     如需改研究主题，请修改该 SVG 中 HELLO、FOCUS、SCOPE、THEMES 对应文字。
[EN] Visible pixel-terminal introduction. Text, themes, and animation are stored
     in assets/pixel-intro.svg. Edit the HELLO, FOCUS, SCOPE, and THEMES labels
     in that SVG when updating the profile.
===============================================================================
--&gt;
&lt;div align=&quot;center&quot;&gt;
  &lt;img src=&quot;./assets/pixel-intro.svg&quot; width=&quot;900&quot; alt=&quot;Hi, I’m hengzi. Control theory and applied mathematics.&quot; /&gt;
&lt;/div&gt;

&lt;!-- &lt;div align=&quot;center&quot;&gt;
  &lt;img src=&quot;./assets/hero-pixel-control.svg&quot; width=&quot;900&quot; alt=&quot;Control, learning, and autonomous systems&quot; /&gt;
  &lt;img src=&quot;./assets/pixel-divider.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
  &lt;img src=&quot;./assets/pixel-header-repositories.svg&quot; width=&quot;900&quot; alt=&quot;Repositories&quot; /&gt;
&lt;/div&gt; --&gt;

&lt;!--
===============================================================================
CUSTOM MODULE — PERSONAL NOTES / 个人自定义内容区（可安全自由编辑）
[ZH] 使用说明：
     1. 本区域位于 MODULE 00 与 MODULE 01 之间，完全独立，不改动原有任何
        SVG 引用、排版容器或 GitHub Actions 自动生成区域。
     2. GitHub 会过滤自定义 CSS/字体，因此本区域用“现有像素分割线 + 等宽
        伪终端代码块 + 复古 &lt;kbd&gt; 键帽标签 + 直角像素徽章”保持整体风格统一，
        不需要新建任何额外文件。
     3. 编写提示：不要把下面的 Markdown 代码块或列表放进未闭合的
        &lt;div align=&quot;center&quot;&gt; 标签里，否则 GitHub 可能无法正常渲染。
     4. 直接替换下方带有 [在这里填写...] 的中文占位文案即可生效；不需要的
        子模块直接删掉或用 HTML 注释包起来即可。
===============================================================================
--&gt;

&lt;!-- 顶部复用现有像素分割线，与上方 MODULE 00 衔接；底部无需重复加，MODULE 01 开头已自带分割线 --&gt;
&lt;div align=&quot;center&quot;&gt;
  &lt;img src=&quot;./assets/pixel-divider.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
&lt;/div&gt;

&lt;!--
[ZH] 子模块 A（可选）：外链动态像素风英文标题
     不需要新建本地 SVG。如需启用，删除本段前后的注释符号即可。
     修改方法：把 lines= 后面的英文改成你的标题（空格用 + 号，多行用 ; 分隔）；
     注意 Press+Start+2P 仅对英文显示像素字体，中文建议写在下方终端代码块中。
--&gt;
&lt;!--
&lt;div align=&quot;center&quot;&gt;
  &lt;img src=&quot;https://readme-typing-svg.demolab.com?font=Press+Start+2P&amp;size=15&amp;pause=1200&amp;color=4CAF50&amp;center=true&amp;vCenter=true&amp;width=900&amp;height=38&amp;lines=PERSONAL+LOG+%2F%2F+ABOUT+%26+NOTES&quot; alt=&quot;Personal Log&quot; /&gt;
&lt;/div&gt;
--&gt;

&lt;!--
[ZH] 子模块 B：伪终端个人自述 / 长文随笔区（推荐用来写大段中英文）
     利用 GitHub 代码块的等宽字体和边框底色，贴合上方 pixel-intro.svg 的终端质感。
     直接修改 ```text 与 ``` 之间的文字即可，支持中英文混排、换行和自由增减行数。
     注意：代码块内的链接不能直接点击，需要可点击链接请放在下方“子模块 C”。
--&gt;
```text
zjin73@profile:~$ cat about.local
┌──────────────────────────────────────────────────────────────────────┐
│ [WHO]     hengzi / Control theory & applied mathematics              │
│ [NOW]     [在这里填写你最近在做的事情、研究课题或关注方向]            │
│ [TOPIC]   [在这里填写关键词，例如：最优控制 / 运动规划 / 智能体]      │
└──────────────────────────────────────────────────────────────────────┘

> [在这里写你想说的大段个人介绍、研究想法、座右铭或主页公告]
> [支持多行自由书写，保持每行长度大致相近，视觉上会更整齐]
> [不需要某一行时直接删掉即可]
```

&lt;!--
[ZH] 子模块 C：可折叠个人清单 / 超链接区（适合放很多内容又不拉长主页）
     - &lt;details open&gt; 表示默认展开；如果想默认折叠，把 open 删掉写成 &lt;details&gt; 即可。
     - &lt;kbd&gt;标签&lt;/kbd&gt; 会渲染成方正的键盘按键样式，很配像素风。
     - 可以在列表里自由放可点击的 Markdown 超链接 [显示文字](https://www.google.com/search?q=https://...)。
     - 如果内容非常多，可以复制整段 &lt;details&gt;...&lt;/details&gt; 建多个折叠分类（如“近期动态”“论文与笔记”“常用工具”）。
--&gt;
&lt;details open&gt;
&lt;summary&gt;&lt;code&gt;▸ [LOGS] 个人笔记、项目与更多信息（点击展开 / 收起）&lt;/code&gt;&lt;/summary&gt;

<br/>

- &lt;kbd&gt;SITE&lt;/kbd&gt; [个人主页 zjin73.github.io](https://zjin73.github.io) — `[在这里补充简介，例如：博客、文章与个人记录]`
- &lt;kbd&gt;SLIDES&lt;/kbd&gt; [Control-Theory-Slides](https://github.com/zjin73/Control-Theory-Slides) — `[在这里补充简介，例如：控制理论讲义与推导笔记]`
- &lt;kbd&gt;PLAN&lt;/kbd&gt; [Motion-Planning](https://github.com/zjin73/Motion-Planning) — `[在这里补充简介，例如：运动规划相关实现与记录]`
- &lt;kbd&gt;NOTE&lt;/kbd&gt; `[在这里新增你想写的任意条目、经历、书单、想法或外部链接]`

&lt;/details&gt;

&lt;!--
[ZH] 子模块 D：直角像素风标签 / 联系方式栏（基于 Shields.io，无需本地图片）
     - style=flat-square 为直角硬边样式，与像素风最协调（不要改成默认圆角）。
     - 修改规则：.../badge/左侧标签-右侧文字-右侧背景色?style=flat-square&amp;labelColor=左侧背景色
       （文字里的空格用下划线 _ 代替，颜色为 6 位十六进制色号且不带 # 号）。
     - 如需添加邮箱，把下方注释掉的 EMAIL 徽章取消注释并替换成你的真实邮箱即可。
--&gt;
&lt;div align=&quot;center&quot;&gt;
  &lt;a href=&quot;https://zjin73.github.io&quot;&gt;
    &lt;img src=&quot;https://img.shields.io/badge/BLOG-zjin73.github.io-1f2328?style=flat-square&amp;labelColor=2ea043&quot; alt=&quot;Blog&quot; /&gt;
  &lt;/a&gt;
  &lt;img src=&quot;https://img.shields.io/badge/FOCUS-Control_Theory_%26_Applied_Math-1f2328?style=flat-square&amp;labelColor=555555&quot; alt=&quot;Focus&quot; /&gt;
  &lt;!--
  &lt;a href=&quot;mailto:your-email@example.com&quot;&gt;
    &lt;img src=&quot;https://img.shields.io/badge/EMAIL-your--email%40example.com-1f2328?style=flat-square&amp;labelColor=1f6feb&quot; alt=&quot;Email&quot; /&gt;
  &lt;/a&gt;
  --&gt;
&lt;/div&gt;

&lt;!--
===============================================================================
CUSTOM MODULE END / 个人自定义内容区结束
[ZH] 以下全部为原有模块，未作任何修改。
===============================================================================
--&gt;



&lt;!--
===============================================================================
MODULE 01 — SYSTEM VIEW / 系统视图
[ZH] network.svg 是可见的闭环系统图。需要修改节点、连线或文字时编辑该 SVG。
[EN] network.svg is the visible closed-loop diagram. Edit that SVG to change
nodes, links, labels, colors, or animation.
===============================================================================
--&gt;
&lt;div align=&quot;center&quot;&gt;
  &lt;img src=&quot;./assets/pixel-divider.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
  &lt;!-- &lt;img src=&quot;./assets/pixel-header-system.svg&quot; width=&quot;900&quot; alt=&quot;System view&quot; /&gt; --&gt;
  <br/>

  &lt;img src=&quot;./assets/network.svg&quot; width=&quot;900&quot; alt=&quot;Pixel network illustrating models, decisions, control, and feedback&quot; /&gt;
  &lt;img src=&quot;./assets/pixel-divider.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
  &lt;!-- &lt;img src=&quot;./assets/pixel-header-contributions.svg&quot; width=&quot;900&quot; alt=&quot;Contributions&quot; /&gt; --&gt;
  <br/>

&lt;!--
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
--&gt;
&lt;!-- REPOSITORY-MODE: FEATURED --&gt;
&lt;!-- FEATURED-REPOSITORIES:START
Motion-Planning
zjin73.github.io
Control-Theory-Slides
Agent-Control-and-Grid
FEATURED-REPOSITORIES:END --&gt;

  &lt;!--
  [ZH] 自动生成区域开始。不要手工修改 START 与 END 之间的内容；
       GitHub Actions 每小时根据上方设置重建像素卡片。
  [EN] Generated region starts below. Do not manually edit content between
       START and END; GitHub Actions rebuilds the pixel cards every hour.
  --&gt;
  &lt;!-- AUTO-REPOSITORIES:START --&gt;
&lt;p align=&quot;center&quot;&gt;
  
  &lt;a href=&quot;https://github.com/zjin73/Motion-Planning&quot;&gt;&lt;img src=&quot;./assets/repositories/motion-planning.svg&quot; width=&quot;405&quot; alt=&quot;Motion-Planning&quot; /&gt;&lt;/a&gt;
  &lt;a href=&quot;https://github.com/zjin73/zjin73.github.io&quot;&gt;&lt;img src=&quot;./assets/repositories/zjin73-github-io.svg&quot; width=&quot;405&quot; alt=&quot;zjin73.github.io&quot; /&gt;&lt;/a&gt;
&lt;/p&gt;
&lt;p align=&quot;center&quot;&gt;
  &lt;a href=&quot;https://github.com/zjin73/Control-Theory-Slides&quot;&gt;&lt;img src=&quot;./assets/repositories/control-theory-slides.svg&quot; width=&quot;405&quot; alt=&quot;Control-Theory-Slides&quot; /&gt;&lt;/a&gt;
  &lt;a href=&quot;https://github.com/zjin73/Agent-Control-and-Grid&quot;&gt;&lt;img src=&quot;./assets/repositories/agent-control-and-grid.svg&quot; width=&quot;405&quot; alt=&quot;Agent-Control-and-Grid&quot; /&gt;&lt;/a&gt;
&lt;/p&gt;
&lt;!-- AUTO-REPOSITORIES:END --&gt;
  &lt;!--
  [ZH] 自动生成区域结束。需要修改卡片样式时编辑 scripts/update_repositories.py。
  [EN] End of generated region. Edit scripts/update_repositories.py to change
       the card design.
  --&gt;

  &lt;!--
  ============================================================================
  MODULE 03 — CONTRIBUTIONS / 贡献动画
  [ZH] 贡献蛇由 .github/workflows/snake.yml 每天生成到 output 分支。
       不要把生成的 SVG 复制到 main 分支。
  [EN] The contribution snake is generated daily by
       .github/workflows/snake.yml and published to the output branch.
       Do not copy the generated SVG files into main.
  ============================================================================
  --&gt;
  &lt;picture&gt;
    &lt;img src=&quot;./assets/pixel-divider.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
    &lt;source media=&quot;(prefers-color-scheme: dark)&quot; srcset=&quot;https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake-dark.svg&quot; /&gt;
    &lt;source media=&quot;(prefers-color-scheme: light)&quot; srcset=&quot;https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake.svg&quot; /&gt;
    &lt;img src=&quot;https://raw.githubusercontent.com/zjin73/zjin73/output/github-contribution-grid-snake.svg&quot; alt=&quot;Animated GitHub contribution snake&quot; /&gt;
  &lt;/picture&gt;
  <br/>

  &lt;!--
  [ZH] 页面底部像素状态条。修改时编辑 assets/pixel-footer.svg。
  [EN] Pixel status strip at the bottom. Edit assets/pixel-footer.svg to change it.
  --&gt;
  &lt;img src=&quot;./assets/pixel-footer.svg&quot; width=&quot;900&quot; alt=&quot;&quot; /&gt;
&lt;/div&gt;
