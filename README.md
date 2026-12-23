# 苏珊珊律师个人网站

正式网址 https://susshan.cn/ ，备案号 沪ICP备2026070828号-1。

在 src/site/ 编辑已发布的 HTML、图片、脚本和样式。src/content.json 的 domain 和 icp 用于构建检查，其余旧字段仅供参考。旧版 src/assets/ 不参与发布。

使用 Python 3.9+ 运行 `python3 scripts/build.py` 检查链接、备案号、规范网址和站点地图，重新生成 dist/。提交时一并提交 dist/。本地预览用 `python3 -m http.server 8080 --directory dist`。

CloudBase 应用 sushan-law-site 使用分支 sushanshan-personal-brand，静态产物目录为 ./dist，部署路径为 /。无需 npm 安装。发布后检查首页、案例详情、备案链接和 sitemap.xml。

## 文章与案件数据

编辑案例和文章时，在各详情页的 Article JSON-LD 中维护 datePublished（本站首次上线）和 dateModified（最近一次内容修订），日期使用 YYYY-MM-DD。构建自动生成署名下的时间、分享标记和站点地图中的 lastmod。同日发布和修订只展示一个日期。法条核对日期单列。

首页累计承办量由 src/caseload.json 提供。更新 count、source 和 updated 后重新构建并提交 dist/。updated 是资料的实际更新日。仅在统计依据与截止日期均可核实时填写 basis 和 asOf，否则两者留为 null，页面仅标出资料更新日期。访问页面或重新部署不刷新这些日期。
