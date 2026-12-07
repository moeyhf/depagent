Gallery 中「显示页面图标」及「属性是否可见 → Title」配置未生效
> 若为「如何使用 / 部署咨询」而非可复现缺陷，请改用 [Discussions · 使用问答](https://github.com/notionnext-org/NotionNext/discussions/new/choose)，Issue 仅用于可跟踪的 Bug。

---

<!--
  !!! 重要 !!!
  请遵守这个模板的格式填写，否则你的Issue将被关闭
-->

**描述bug**

首先感谢作者以及各位维护者一直以来对项目的维护与更新！
这是 #4293 修复后的回归测试结果。
由于我没有权限重新打开原 Issue，所以单独提交一个新的 Issue 继续反馈。
我更新到最新 main 后重新部署进行了测试，目前这个问题似乎仍然存在。
另外，在继续测试过程中，我发现了一个新的现象，感觉可能与这个问题有关。
我分别测试了下面两种配置：

情况一
* 显示页面图标：关闭
* 属性是否可见：Title 设置为不可见
Notion 中显示符合配置，但网站端仍然显示页面图标和 Title。
<img width="8112" height="1766" alt="Image" src="https://github.com/user-attachments/assets/1453972c-105d-430f-8252-3d95bf6119ea" />

情况二
* 显示页面图标：关闭
* 属性是否可见：Title 设置为可见
Notion 中显示同样符合配置，但网站端依然显示页面图标。
<img width="8112" height="1863" alt="Image" src="https://github.com/user-attachments/assets/e92ffe78-5a04-4523-affa-4d27a60f937c" />

我已经更新到最新 main 并重新部署，多次刷新页面测试，结果一致。
不确定这两个现象是否属于同一个问题，所以一起反馈，希望对定位有所帮助。

**期望的正常结果**
Gallery 应与 Notion 配置保持一致。
* 当关闭 显示页面图标 时，网站端不再显示页面图标；
* 当 属性是否可见 中将 Title 设置为不可见时，网站端不显示 Title。

**复现步骤**
1. 更新到最新 main 并重新部署；
2. 打开一个 Gallery 页面；
3. 测试以下两种配置：
    * 显示页面图标：关闭；Title：不可见；
    * 显示页面图标：关闭；Title：可见；
4. 刷新页面查看网站端显示结果。

**环境**

- 【必填】NotionNext版本 [例如. 4.10.8]
- 【必填】主题 [hexo]
- 【必填】部署方案 [vercel]
- 【可选】操作系统: [iOS, Android, windows]
- 【可选】浏览器 [chrome, safari, firefox]

**补充说明**
【可选】与问题相关的其它说明
