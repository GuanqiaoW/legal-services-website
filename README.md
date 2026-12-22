# 苏珊珊律师个人网站

正式网址 https://susshan.cn/ ，备案号 沪ICP备2026070828号-1。

在 src/site/ 编辑已发布的 HTML、图片、脚本和样式。src/content.json 的 domain 和 icp 用于构建检查，其余旧字段仅供参考。旧版 src/assets/ 不参与发布。

使用 Python 3.9+ 运行 `python3 scripts/build.py` 检查链接、备案号、规范网址和站点地图，重新生成 dist/。提交时一并提交 dist/。本地预览用 `python3 -m http.server 8080 --directory dist`。

CloudBase 应用 sushan-law-site 使用分支 sushanshan-personal-brand，静态产物目录为 ./dist，部署路径为 /。无需 npm 安装。发布后检查首页、案例详情、备案链接和 sitemap.xml。
