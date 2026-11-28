"""Build a portable, multi-page static website using only Python's standard library."""
from __future__ import annotations

import html
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "src/content.json").read_text(encoding="utf-8"))
OUT = ROOT / "dist"
BASE = DATA["domain"].rstrip("/")

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
shutil.copytree(ROOT / "src/assets", OUT / "assets")


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def rel_root(path: str) -> str:
    depth = len(path.strip("/").split("/")) if path.strip("/") else 0
    return "../" * depth


def href(path: str, label: str, css: str = "") -> str:
    root = "{ROOT}"
    path = path.lstrip("/")
    target = root + path
    if path and not path.endswith("/") and "." not in path.split("/")[-1]:
        target += "/"
    return f'<a class="{esc(css)}" href="{target}">{label}</a>'


def card(item: dict, prefix: str, eyebrow: str = "业务方向") -> str:
    return (
        f'<a class="service-card" href="{{ROOT}}{prefix}/{esc(item["slug"])}/">'
        f'<span class="eyebrow">{esc(eyebrow)}</span><h3>{esc(item["title"])}</h3>'
        f'<p>{esc(item["short"])}</p><span class="card-link">了解业务</span></a>'
    )


def section(title: str, body: str, eyebrow: str = "", css: str = "") -> str:
    label = f'<p class="eyebrow">{esc(eyebrow)}</p>' if eyebrow else ""
    heading = f'<h2>{title}</h2>' if title else ""
    return f'<section class="section {esc(css)}"><div class="container">{label}{heading}{body}</div></section>'


def common_nav() -> str:
    links = [("services/", "业务领域"), ("cases/", "案例栏目"), ("articles/", "实务问答"), ("about/", "关于苏律师")]
    return "".join(href(path, label) for path, label in links)


def render(path: str, title: str, description: str, body: str, jsonld: dict | None = None) -> None:
    folder = OUT / path
    folder.mkdir(parents=True, exist_ok=True)
    root = rel_root(path)
    canonical_path = "/" + path.strip("/") + ("/" if path else "")
    jsonld_tag = ""
    if jsonld:
        jsonld_tag = '<script type="application/ld+json">' + json.dumps(jsonld, ensure_ascii=False) + "</script>"
    page = f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}｜{esc(DATA["name"])}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index,follow,max-image-preview:large">
  <link rel="canonical" href="{BASE}{canonical_path}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{esc(title)}｜{esc(DATA["name"])}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{BASE}{canonical_path}">
  <meta name="theme-color" content="#13263b">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{root}assets/style.css">
  <script defer src="{root}assets/app.js"></script>
  {jsonld_tag}
</head>
<body id="top">
  <a class="skip-link" href="#main">跳转到正文</a>
  <header class="site-header">
    <div class="container header-inner">
      {href("", '<span class="brand-mark">苏</span><span class="brand-copy"><strong>苏珊珊律师</strong><small>上海申浩律师事务所 · 上海</small></span>', "brand")}
      <button class="menu-toggle" type="button" aria-label="展开导航" aria-expanded="false" aria-controls="site-nav"><span></span><span></span></button>
      <nav id="site-nav" class="site-nav" aria-label="主导航">{common_nav()}</nav>
      {href("contact/", "咨询方式", "button button-small header-cta")}
    </div>
  </header>
  <main id="main">{body}</main>
  <footer class="site-footer">
    <div class="container footer-main">
      <div><a class="footer-brand" href="{root}">苏珊珊律师</a><p>{esc(DATA["firm"])} · {esc(DATA["city"])}</p><p class="muted">婚姻家事 · 继承 · 分家析产</p></div>
      <div class="footer-note"><p>网站用于介绍律师执业信息与业务方向。页面内容不构成对具体案件的法律意见或结果承诺。</p><a href="{esc(DATA["firmUrl"])}" target="_blank" rel="noopener noreferrer">访问申浩律师事务所官网</a></div>
    </div>
    <div class="container footer-bottom"><span>© 2026 苏珊珊律师个人品牌网站</span><a href="#top">返回顶部</a></div>
  </footer>
  <div class="mobile-contact">{href("services/", "业务领域")}{href("contact/", "咨询方式", "button")}</div>
</body>
</html>'''
    (folder / "index.html").write_text(page.replace("{ROOT}", root), encoding="utf-8")


PERSON_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Person",
    "name": DATA["name"],
    "jobTitle": "律师",
    "worksFor": {"@type": "LegalService", "name": DATA["firm"], "url": DATA["firmUrl"]},
    "areaServed": {"@type": "City", "name": DATA["city"]},
    "knowsAbout": ["婚姻家事", "继承", "分家析产", "家庭财产争议"]
}

practice_cards = '<div class="cards">' + "".join(card(item, "services") for item in DATA["services"]) + "</div>"
focus_grid = '<div class="focus-grid">' + "".join(
    f'<article><span class="number">0{i + 1}</span><h3>{esc(title)}</h3><p>{esc(desc)}</p></article>'
    for i, (title, desc) in enumerate([
        ("看清家庭关系", "先整理家庭成员、关系变化和已经发生的协商或诉讼。"),
        ("梳理财产线索", "核对财产来源、登记情况、资金往来和相关约定。"),
        ("明确争议节点", "将主要问题和对应材料放进同一条时间线。"),
        ("讨论后续路径", "结合材料说明需要进一步核实的事项与可选处理方式。")
    ])
) + "</div>"
faq_html = '<div class="faq-list">' + "".join(
    f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in DATA["faqs"]
) + "</div>"
home_hero = f'''<section class="hero">
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="eyebrow eyebrow-light">{esc(DATA["firm"])} <span></span> {esc(DATA["city"])}</p>
      <h1>家庭财产争议，<br><em>先把事实与关系理清。</em></h1>
      <p class="hero-lead">{esc(DATA["intro"])}</p>
      <div class="hero-actions">{href("services/", "查看业务领域", "button button-gold")}{href("about/", "了解苏律师", "button button-outline")}</div>
      <div class="hero-tags"><span>婚姻家事</span><span>继承</span><span>分家析产</span></div>
    </div>
    <div class="hero-art" aria-hidden="true">
      <div class="art-orbit orbit-one"></div><div class="art-orbit orbit-two"></div>
      <div class="art-seal">苏</div>
      <div class="art-caption"><span>家庭与财产争议</span><strong>关系 · 权属 · 证据</strong></div>
      <svg class="skyline" viewBox="0 0 650 240" role="presentation" focusable="false">
        <path d="M0 212h650M48 212v-54h45v54m17 0v-89h58v89m20 0v-62h43v62m18 0v-126h60v126m19 0v-82h48v82m18 0v-55h55v55m18 0v-105h45v105m22 0v-72h52v72m18 0v-43h48v43" />
        <path d="M190 150l30-68 30 68m80 5 33-112 34 112m125 0 22-75 22 75" />
        <path class="skyline-accent" d="M220 82v-38m113-12V3m159 75V44M0 229h650" />
      </svg>
    </div>
  </div>
</section>'''

trust = f'''<div class="trust-layout"><div class="trust-intro"><p class="eyebrow">先梳理问题</p><h2>把复杂的家庭财产关系，<br>拆成可以核对的事实。</h2><p>家庭成员多、财产形成时间长、文件分散时，先建立清晰的事实框架，再判断争议重点。</p></div><div class="trust-panel">{focus_grid}</div></div>'''
home_body = home_hero
home_body += section("从具体争议出发", practice_cards, "主要业务方向")
home_body += section("先理关系，再核材料", trust, "沟通与分析方式", "section-soft")
home_body += section("案例内容逐步整理中", '<div class="empty-state"><div class="empty-symbol">案</div><div><h3>只发布经核实并确认可公开的案例</h3><p>案例栏目已预留。后续将根据材料补充案件背景、代理角色、程序阶段与实际结果，不用虚构示例替代真实经历。</p></div><a class="text-link" href="{ROOT}cases/">查看案例栏目</a></div>', "案例与实务")
home_body += section("初次沟通常见问题", faq_html, "先了解沟通方式", "section-faq")
home_body += section("了解苏律师的业务方向", '<div class="closing-panel"><div><p class="eyebrow eyebrow-light">{LAW FIRM}</p><h2>先把问题讲清楚，<br>再讨论下一步。</h2><p>具体执业信息与咨询渠道，请通过律所官方渠道核实。</p></div><div class="closing-actions"><a class="button button-gold" href="{ROOT}contact/">查看咨询方式</a><a class="button button-outline" href="https://www.sunhold.com.cn/" target="_blank" rel="noopener noreferrer">访问申浩律所官网</a></div></div>', "联系与咨询")
home_body = home_body.replace("{ROOT}", "{ROOT}").replace("{LAW FIRM}", esc(DATA["firm"]))
render("", "上海婚姻家事、继承与分家析产律师", "苏珊珊律师，上海申浩律师事务所律师，主要业务方向包括婚姻家事、继承、分家析产及家庭财产争议。", home_body, PERSON_SCHEMA)

services_intro = '<div class="intro-narrow"><p>围绕家庭关系与财产权益，介绍婚姻家事、继承、分家析产等业务方向。页面用于说明服务范围，不对具体案件作预判。</p></div>'
render("services", "业务领域", "苏珊珊律师在上海提供婚姻家事、继承、分家析产及家庭财产争议相关法律服务。", section("围绕家庭关系与财产权益", services_intro + practice_cards, "苏珊珊律师 · 上海") + section("沟通前可以整理", '<div class="material-list"><span>家庭成员与关系变化</span><span>财产取得和登记材料</span><span>协议、裁判或调解文件</span><span>关键事件时间线</span></div>', "准备信息", "section-soft"))

for item in DATA["services"]:
    topic_list = "".join(f"<li>{esc(x)}</li>" for x in item["topics"])
    material_list = "".join(f"<li>{esc(x)}</li>" for x in item["materials"])
    body = f'''<section class="page-hero"><div class="container"><p class="eyebrow">苏珊珊律师 · {esc(DATA["city"])}</p><p class="breadcrumb">{href("", "首页")} / {href("services/", "业务领域")} / {esc(item["title"])}</p><h1>{esc(item["title"])}</h1><p>{esc(item["intro"])}</p></div></section>'''
    body += section("常见关注事项", f'<div class="article-grid"><div class="article-copy"><p>{esc(item["short"])}</p><p>具体争议需要结合事实、证据和案件阶段分析。本页面介绍业务范围，不构成针对个案的处理意见。</p></div><ul class="check-list">{topic_list}</ul></div>', "业务说明")
    body += section("初次沟通可整理的材料", f'<div class="material-list">{"".join(f"<span>{esc(x)}</span>" for x in item["materials"])}</div>', "信息准备", "section-soft")
    body += section("相关问题", faq_html, "先了解沟通方式")
    body += section("回到全部业务领域", '<div class="simple-cta"><p>如涉及多个家庭成员或不同类型的财产争议，可先按时间顺序整理事实与材料。</p><a class="button button-dark" href="{ROOT}contact/">查看咨询方式</a></div>')
    render("services/" + item["slug"], item["title"] + "律师", "上海苏珊珊律师提供" + item["title"] + "相关法律服务，介绍常见争议范围与初次沟通材料。", body)

render("cases", "案例栏目", "苏珊珊律师的案例栏目预留页面。案例资料核实并确认可公开后更新。", section("案例内容正在整理", '<div class="empty-state empty-large"><div class="empty-symbol">案</div><div><p class="eyebrow">CASE NOTES</p><h2>不展示未经核实的案例。</h2><p>后续案例将说明争议类型、律师代理角色、程序阶段和法院处理结果。涉及当事人隐私的信息将按可公开范围处理。</p><p class="muted">当前暂无已发布案例。</p></div></div>', "案例与程序") + section("案例发布结构已预留", '<div class="features"><article><span class="number">01</span><h3>案件背景</h3><p>概述争议财产、家庭关系与主要问题。</p></article><article><span class="number">02</span><h3>代理角色</h3><p>明确苏律师在案件中的实际代理阶段与工作范围。</p></article><article><span class="number">03</span><h3>程序结果</h3><p>准确区分立案、指令再审、发回重审、调解和改判等结果。</p></article></div>', "内容规范", "section-soft"))

render("articles", "实务问答", "围绕婚姻家事、继承和分家析产整理实务问答。内容经核实后逐步更新。", section("实务问答逐步更新", '<div class="empty-state"><div class="empty-symbol">问</div><div><h3>内容整理中</h3><p>计划围绕家庭财产关系、继承与析产交叉问题、初次咨询材料准备等主题发布问答。具体文章经律师审核后再上线。</p></div></div>', "文章与问答") + section("网站信息说明", '<div class="article-copy"><p>本站介绍苏珊珊律师的执业机构、地区和主要业务方向。执业履历、联系方式及个案信息以律所官方信息和律师核实内容为准。</p></div>'))

about_body = f'''<section class="page-hero"><div class="container"><p class="eyebrow">律师介绍 · {esc(DATA["city"])}</p><p class="breadcrumb">{href("", "首页")} / 关于苏律师</p><h1>苏珊珊律师</h1><p>上海申浩律师事务所 · 上海</p></div></section>'''
about_body += section("主要业务方向", '<div class="about-columns"><div><p class="lead">{INTRO}</p><p>主要业务涉及婚姻家事、继承、分家析产等家庭财产争议。沟通中关注家庭关系、财产来源、相关文件和争议所处阶段。</p></div><div class="profile-card"><div class="profile-seal">苏</div><div><strong>苏珊珊律师</strong><span>上海申浩律师事务所</span><span>执业地区：上海</span></div></div></div>'.replace("{INTRO}", esc(DATA["intro"])), "个人简介")
about_body += section("业务范围", practice_cards, "当前公开信息")
about_body += section("资料说明", '<div class="notice-box"><p>本站暂展示已确认的姓名、执业机构、地区和主要业务方向。教育背景、执业年限、律师执业证号、个人联系方式及案例信息，将在律师本人核实后补充。</p></div>', "信息核验", "section-soft")
render("about", "关于苏珊珊律师", "苏珊珊律师执业于上海申浩律师事务所，主要业务方向为婚姻家事、继承与分家析产。", about_body, PERSON_SCHEMA)

contact_body = f'''<section class="page-hero"><div class="container"><p class="eyebrow">咨询与联系</p><p class="breadcrumb">{href("", "首页")} / 咨询方式</p><h1>通过律所官方渠道确认咨询方式</h1><p>为保证联系信息准确，本站暂不展示未经苏律师确认的个人电话、微信或在线收集表单。</p></div></section>'''
contact_body += section("联系前可以准备", '<div class="material-list"><span>希望咨询的主要问题</span><span>相关家庭成员及关系</span><span>争议财产与关键时间点</span><span>已有协议或裁判材料</span></div>', "初次沟通")
contact_body += section("申浩律师事务所官方渠道", f'<div class="contact-card"><div><p class="eyebrow">OFFICIAL CHANNEL</p><h2>{esc(DATA["firm"])}</h2><p>请在联系律所时说明希望咨询苏珊珊律师，并通过律所官方渠道核实当前接洽安排。</p></div><a class="button button-dark" href="{esc(DATA["firmUrl"])}" target="_blank" rel="noopener noreferrer">访问申浩律所官网</a></div>', "联系苏律师", "section-soft")
contact_body += section("隐私提示", '<div class="article-copy"><p>本网站没有接入咨询表单，也不会通过页面收集或存储案情材料。请勿在公开评论或未核实的渠道发送身份证件、银行账户、未公开裁判材料等敏感信息。</p></div>')
render("contact", "咨询方式", "通过上海申浩律师事务所官方渠道确认苏珊珊律师的咨询接洽方式。", contact_body)

render("404", "页面未找到", "你访问的页面不存在。", section("页面未找到", '<div class="simple-cta"><p>请返回首页查看苏珊珊律师的业务介绍。</p><a class="button button-dark" href="{ROOT}">返回首页</a></div>'))
shutil.copyfile(OUT / "404/index.html", OUT / "404.html")
standalone_404 = OUT / "404.html"
standalone_404.write_text(standalone_404.read_text(encoding="utf-8").replace("../assets/", "assets/").replace("../", "./"), encoding="utf-8")
(OUT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")
routes = ["/", "/services/", *["/services/" + x["slug"] + "/" for x in DATA["services"]], "/cases/", "/articles/", "/about/", "/contact/"]
urls = "".join(f"  <url><loc>{BASE}{route}</loc></url>\n" for route in routes)
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
(OUT / "CNAME").write_text("sushanshanlaw.cn\n", encoding="utf-8")
print(f"Built static site: {len(list(OUT.rglob('index.html')))} pages")
