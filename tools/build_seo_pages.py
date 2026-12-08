#!/usr/bin/env python3
"""生成 SEO/GEO 静态页面并补充结构化数据。可重复运行（幂等）。

  python3 tools/build_seo_pages.py

- /price/list/        完整价目表（数据来自 price/app.js，经 tools/extract-pricing.js 读取）
- /about/ /en/about/  关于郑中（品牌与公司关系、消歧、可核验信息）
- 服务页：把页面上已有 FAQ 原文写成 FAQPage 结构化数据
- 服务页与指南页：WebPage 补 dateModified；指南页补 Article
"""
import html, json, re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://zhengzhong.tech"
ICP = "豫ICP备2026039799号"
USCC = "91410105MAK185JD9W"
PRICE_CHECKED = "2026-11-06"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def git_date(rel):
    out = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%cs", "--invert-grep",
                          "--grep=SEO/GEO week 1", "--grep=PNG favicon", "origin/main", "--", rel],
                         capture_output=True, text=True).stdout.strip()
    return out or None


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"


ORG_REF = {"@id": SITE + "/#organization"}


def page_from_template(template_rel, *, lang, title, description, path, alternates, graph, main_html, extra_css=""):
    """沿用现有页面的头部导航、隐私组件与页脚，只替换 <head> 元数据和 <main>。"""
    t = read(template_rel)
    head_start = t.index("<title>")
    head_end = t.index("<!-- ZZ-PRIVACY-ASSETS -->")
    url = SITE + path
    alt = "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{p}">' for h, p in alternates)
    head = (
        f"<title>{html.escape(title)}</title>\n"
        f'<meta name="description" content="{html.escape(description)}">\n'
        f'<link rel="canonical" href="{url}">\n{alt}\n'
        '<link rel="icon" href="/assets/optimized/zhengzhong-logo-96.webp" type="image/webp">'
        '<link rel="icon" type="image/png" sizes="96x96" href="/assets/optimized/zhengzhong-logo-96.png">\n'
        '<link rel="stylesheet" href="/assets/service-pages.css">\n'
        '<meta property="og:type" content="website">\n'
        f'<meta property="og:title" content="{html.escape(title)}">\n'
        f'<meta property="og:description" content="{html.escape(description)}">\n'
        f'<meta property="og:url" content="{url}">\n'
        '<meta property="og:image" content="https://zhengzhong.tech/assets/optimized/zhengzhong-logo-256.webp">\n'
        '<meta name="twitter:card" content="summary">\n'
        + ld({"@context": "https://schema.org", "@graph": graph}) + "\n"
        + (f"<style>{extra_css}</style>\n" if extra_css else "")
    )
    t = t[:head_start] + head + t[head_end:]
    m0, m1 = t.index("<main"), t.index("</main>") + len("</main>")
    return t[:m0] + main_html + t[m1:]


def money(v):
    return f"${v:.2f}"


# ---------------------------------------------------------------- 价目表
def build_price_list():
    data = json.loads(subprocess.run(["node", str(ROOT / "tools/extract-pricing.js")],
                                     capture_output=True, text=True, check=True).stdout)
    p = data["pricing"]
    weights = list(p["weightLabels"].keys())
    tiers = ["trial", "small", "medium", "large"]
    rows = "".join(
        f'<tr><th scope="row">{p["weightLabels"][w]}</th>' + "".join(f"<td>{money(p['fulfillment'][t]['rates'][w])}</td>" for t in tiers) + "</tr>"
        for w in weights)
    head = "".join(f'<th scope="col">{html.escape(p["fulfillment"][t]["label"])}</th>' for t in tiers)
    storage = "".join(f'<tr><th scope="row">{s["label"]}</th><td>{money(s["price"])} / 立方米/天</td></tr>' for s in data["fulfillmentStoragePrices"])
    addon_ids = set(data["fulfillmentAddonIds"])
    addons = "".join(
        f'<tr><th scope="row">{html.escape(a["name"])}</th><td>{"单询" if a.get("manual") else money(a["price"]) + " / " + a["unit"]}</td><td>{html.escape(a.get("note", ""))}</td></tr>'
        for a in p["addons"])
    simple = lambda group: "".join(f'<tr><th scope="row">{html.escape(v["label"])}</th><td>{money(v["price"])}</td></tr>' for v in group.values())
    rules = data["rules"]
    li = lambda xs: "".join(f"<li>{html.escape(x)}</li>" for x in xs)

    main = f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="面包屑导航"><a href="/">首页</a><span aria-hidden="true">/</span><a href="/price/">自助报价</a><span aria-hidden="true">/</span><span aria-current="page">完整价目表</span></nav>
    <div class="eyebrow">费用 · 文字版价目表</div>
    <h1>郑中海外仓美国仓完整价目表</h1>
    <p class="lead">郑中海外仓（河南郑中科技有限公司运营）美国仓的仓内操作单价如下，单位为美元。普货一件代发 0–1 kg、日单量 0–49 单时，订单处理费为 {money(p['fulfillment']['trial']['rates']['0-1'])}/单；同一订单第 2 件起每件加收 $0.30 续件费。尾程运费、清关与头程不在本表内。价格核对日期：{PRICE_CHECKED}，最终费用以人工确认为准。</p>
    <div class="actions"><a class="button" href="/price/">打开自助报价</a><a class="button secondary" href="/services/fulfillment/">一件代发服务说明</a></div>
  </div></div>
  <nav class="jump-links" aria-label="本页目录"><div class="container"><a href="#fulfillment">一件代发</a><a href="#y2">Y2 换单</a><a href="#transfer">移仓换标</a><a href="#letters">感谢信</a><a href="#storage">仓储费</a><a href="#addons">增值服务</a></div></nav>
  <div class="container content">
    <article>
      <section id="fulfillment">
        <h2>一、一件代发订单处理费（普货，美元/单）</h2>
        <p>按单个订单打包后的包裹总重量和日单量档位计费。正好 50、100、500 单进入较高数量档。敏感货在对应档位每单加 $0.10，选择敏感货不代表货物已确认可以接收。</p>
        <div class="table-wrap" tabindex="0" role="region" aria-label="一件代发订单处理费"><table class="guide-table"><caption>普货订单处理费（美元/单）</caption><thead><tr><th scope="col">包裹重量</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>
        <ul>{li(rules["fulfillment"])}</ul>
        <p>清点上架费按箱另计：单箱 1 个 SKU $0/箱，2–5 个 SKU $1/箱，超过 5 个 SKU $2/箱，不计入每单处理费。</p>
      </section>
      <section id="y2">
        <h2>二、Y2 换单（美元/单）</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="Y2 换单"><table class="guide-table"><thead><tr><th scope="col">单量档位</th><th scope="col">单价</th></tr></thead><tbody>{simple(p["y2Exchange"])}</tbody></table></div>
        <ul>{li(rules["y2Exchange"][2:])}</ul>
      </section>
      <section id="transfer">
        <h2>三、移仓换标</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="移仓换标"><table class="guide-table"><thead><tr><th scope="col">项目</th><th scope="col">单价（美元/件）</th></tr></thead><tbody>{simple(p["relocation"]["volume"])}{simple(p["relocation"]["sku"])}</tbody></table></div>
        <ul>{li(rules["relocation"])}</ul>
      </section>
      <section id="letters">
        <h2>四、感谢信（美元/单）</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="感谢信"><table class="guide-table"><thead><tr><th scope="col">单量档位</th><th scope="col">单价</th></tr></thead><tbody>{simple(p["whatnot"])}</tbody></table></div>
      </section>
      <section id="storage">
        <h2>五、仓储费（按库龄）</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="仓储费"><table class="guide-table"><thead><tr><th scope="col">库龄</th><th scope="col">单价</th></tr></thead><tbody>{storage}</tbody></table></div>
      </section>
      <section id="addons">
        <h2>六、增值服务与物料</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="增值服务与物料"><table class="guide-table"><thead><tr><th scope="col">项目</th><th scope="col">单价</th><th scope="col">说明</th></tr></thead><tbody>{addons}</tbody></table></div>
        <ul>{li(rules["otherServices"][1:])}</ul>
      </section>
      <section id="contact">
        <h2>询价与确认</h2>
        <p>以上为仓内操作单价，不同计费单位不能直接相加成一个“每单总价”。需要确认报价，请用<a href="/price/">自助报价</a>生成询价摘要，或联系团队：微信 zhengzhonghwc，邮箱 <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a>。仓网为特拉华两处自营仓，以及堪萨斯城和洛杉矶合作仓。</p>
      </section>
    </article>
  </div>
</main>'''
    path = "/price/list/"
    title = "美国海外仓完整价目表｜郑中海外仓"
    desc = "郑中海外仓美国仓仓内操作价目表：一件代发订单处理费（按重量与日单量）、Y2 换单、移仓换标、感谢信、按库龄仓储费和增值服务单价，美元计价。"
    graph = [
        {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title, "description": desc,
         "inLanguage": "zh-CN", "isPartOf": {"@id": SITE + "/#website"}, "publisher": ORG_REF, "dateModified": PRICE_CHECKED,
         "breadcrumb": {"@id": SITE + path + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": SITE + path + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "自助报价", "item": SITE + "/price/"},
            {"@type": "ListItem", "position": 3, "name": "完整价目表", "item": SITE + path}]},
    ]
    write("price/list/index.html", page_from_template(
        "guides/fulfillment-quote-worksheet/index.html", lang="zh", title=title, description=desc, path=path,
        alternates=[("zh-CN", path)], graph=graph, main_html=main,
        extra_css=".guide-table th,.guide-table td{min-width:90px;overflow-wrap:anywhere}"))


# ---------------------------------------------------------------- 关于郑中
def build_about():
    zh_path, en_path = "/about/", "/en/about/"
    alts = [("zh-CN", zh_path), ("en", en_path), ("en-US", en_path), ("x-default", zh_path)]
    zh_main = f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="面包屑导航"><a href="/">首页</a><span aria-hidden="true">/</span><span aria-current="page">关于郑中</span></nav>
    <div class="eyebrow">品牌与公司</div>
    <h1>关于郑中海外仓</h1>
    <p class="lead">郑中海外仓（英文名 Zhengzhong Fulfillment）是河南郑中科技有限公司运营的美国海外仓品牌，官网为 zhengzhong.tech。美国仓网包括特拉华州两处自营仓，以及堪萨斯城和洛杉矶两处合作仓，主要提供一件代发、移仓换标、直邮换单（Y2）和 FBA 中转服务。</p>
    <div class="actions"><a class="button" href="/price/">自助报价</a><a class="button secondary" href="/#services">查看服务</a></div>
  </div></div>
  <div class="container content">
    <article>
      <section id="company">
        <h2>品牌与运营公司</h2>
        <ul>
          <li>品牌：郑中海外仓（Zhengzhong Fulfillment，曾用英文写法 Zhengzhong Overseas Warehouse）</li>
          <li>运营公司：河南郑中科技有限公司</li>
          <li>统一社会信用代码：{USCC}</li>
          <li>网站备案：<a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener">{ICP}</a></li>
          <li>公司关系：河南郑中科技有限公司是河南省郑中建设工程有限公司的独立子公司</li>
          <li>总部：河南省郑州市金水区</li>
        </ul>
      </section>
      <section id="name">
        <h2>名称说明</h2>
        <p>市场上有多家名称含“郑中科技”的企业。郑中海外仓只由河南郑中科技有限公司运营，与其他同名或近似名称的企业无关。核对时请以本站 zhengzhong.tech、上述统一社会信用代码和工商登记信息为准。</p>
      </section>
      <section id="network">
        <h2>美国仓网</h2>
        <ul>
          <li>美东 · 特拉华州：两处自营仓（60 号仓、300 号仓）</li>
          <li>美中 · 堪萨斯城：合作仓</li>
          <li>美西 · 洛杉矶：合作仓</li>
        </ul>
        <p>具体发往哪处仓库、预约要求和操作安排，需要按每批货物与团队确认。</p>
      </section>
      <section id="services">
        <h2>主要服务</h2>
        <ul>
          <li><a href="/services/fulfillment/">美国海外仓一件代发</a></li>
          <li><a href="/services/inventory-transfer/">移仓换标</a></li>
          <li><a href="/services/shipping-label-replacement/">直邮换单与 Y2</a></li>
          <li><a href="/price/list/">完整价目表</a> · <a href="/price/">自助报价</a></li>
        </ul>
      </section>
      <section id="contact">
        <h2>联系方式</h2>
        <p>邮箱 <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a> · 电话 <a href="tel:+8615238695371">+86 152 3869 5371</a> · 微信 zhengzhonghwc</p>
      </section>
    </article>
  </div>
</main>'''
    en_main = f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span aria-hidden="true">/</span><span aria-current="page">About</span></nav>
    <div class="eyebrow">Brand and company</div>
    <h1>About Zhengzhong Fulfillment</h1>
    <p class="lead">Zhengzhong Fulfillment (郑中海外仓) is a U.S. warehousing and fulfillment brand operated by Henan Zhengzhong Technology Co., Ltd. Its network includes two company-operated warehouses in Delaware and partner warehouses in Kansas City and Los Angeles. Main services are ecommerce order fulfillment, inventory transfer and relabeling, Y2 shipping label replacement, and FBA prep and forwarding.</p>
    <div class="actions"><a class="button" href="/en/price/">Get an estimate</a><a class="button secondary" href="/en/#services">Our services</a></div>
  </div></div>
  <div class="container content">
    <article>
      <section id="company">
        <h2>Brand and operating company</h2>
        <ul>
          <li>Brand: Zhengzhong Fulfillment (Chinese: 郑中海外仓; earlier English form: Zhengzhong Overseas Warehouse)</li>
          <li>Operating company: Henan Zhengzhong Technology Co., Ltd. (河南郑中科技有限公司)</li>
          <li>Unified Social Credit Code: {USCC}</li>
          <li>China website filing: {ICP}</li>
          <li>Parent company: Henan Zhengzhong Construction Engineering Co., Ltd. (河南省郑中建设工程有限公司); the operating company is an independent subsidiary</li>
          <li>Headquarters: Jinshui District, Zhengzhou, Henan, China</li>
        </ul>
      </section>
      <section id="name">
        <h2>About the name</h2>
        <p>Several unrelated companies use names similar to “Zhengzhong Technology”. Zhengzhong Fulfillment is operated only by Henan Zhengzhong Technology Co., Ltd. Please verify using this website, zhengzhong.tech, and the registration code above.</p>
      </section>
      <section id="network">
        <h2>U.S. warehouse network</h2>
        <ul>
          <li>East · Delaware: two company-operated warehouses</li>
          <li>Central · Kansas City: partner warehouse</li>
          <li>West · Los Angeles: partner warehouse</li>
        </ul>
      </section>
      <section id="services">
        <h2>Services</h2>
        <ul>
          <li><a href="/en/services/fulfillment/">U.S. order fulfillment</a></li>
          <li><a href="/en/services/inventory-transfer/">Inventory transfer and relabeling</a></li>
          <li><a href="/en/services/shipping-label-replacement/">Y2 shipping label replacement</a></li>
        </ul>
      </section>
      <section id="contact">
        <h2>Contact</h2>
        <p>Email <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a> · Phone <a href="tel:+8615238695371">+86 152 3869 5371</a> · WeChat zhengzhonghwc</p>
      </section>
    </article>
  </div>
</main>'''
    for lang, path, main, title, desc, tpl in [
        ("zh", zh_path, zh_main, "关于郑中海外仓｜河南郑中科技有限公司",
         "郑中海外仓（Zhengzhong Fulfillment）由河南郑中科技有限公司运营：公司信息、统一社会信用代码、网站备案号、美国仓网、主要服务与联系方式。",
         "guides/fulfillment-quote-worksheet/index.html"),
        ("en", en_path, en_main, "About Zhengzhong Fulfillment | Henan Zhengzhong Technology",
         "Zhengzhong Fulfillment (郑中海外仓) is operated by Henan Zhengzhong Technology Co., Ltd.: company details, registration code, U.S. warehouse network, services and contact.",
         "en/services/fulfillment/index.html"),
    ]:
        graph = [{"@type": "AboutPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title,
                  "description": desc, "inLanguage": "zh-CN" if lang == "zh" else "en-US",
                  "isPartOf": {"@id": SITE + "/#website"}, "about": ORG_REF, "mainEntity": ORG_REF}]
        page = page_from_template(tpl, lang=lang, title=title, description=desc, path=path, alternates=alts,
                                  graph=graph, main_html=main)
        if lang == "en":  # 模板页的语言切换链接指向服务页，这里改为中文关于页
            page = page.replace('href="/services/fulfillment/" lang="zh-CN"', 'href="/about/" lang="zh-CN"')
        write(path.strip("/") + "/index.html", page)


# ---------------------------------------------------------------- FAQ 与日期
def enrich_existing():
    pages = ["services/fulfillment/index.html", "services/inventory-transfer/index.html",
             "services/shipping-label-replacement/index.html", "en/services/fulfillment/index.html",
             "en/services/inventory-transfer/index.html", "en/services/shipping-label-replacement/index.html",
             "guides/inventory-transfer-checklist/index.html", "guides/fulfillment-quote-worksheet/index.html"]
    for rel in pages:
        h = read(rel)
        date = git_date(rel)
        m = re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)
        data = json.loads(m.group(1))
        url = None
        for node in data["@graph"]:
            if node.get("@type") == "WebPage":
                url = node["url"]
                if date and not node.get("dateModified"):
                    node["dateModified"] = date
        if rel.startswith("guides/") and not any(n.get("@type") == "Article" for n in data["@graph"]):
            wp = next(n for n in data["@graph"] if n.get("@type") == "WebPage")
            data["@graph"].append({"@type": "Article", "@id": url + "#article", "headline": wp["name"].split("｜")[0],
                                   "description": wp.get("description", ""), "inLanguage": "zh-CN",
                                   "mainEntityOfPage": {"@id": wp["@id"]}, "author": ORG_REF, "publisher": ORG_REF,
                                   **({"dateModified": date} if date else {})})
        sec = re.search(r'<section id="faq"[^>]*>(.*?)</section>', h, re.S)
        if sec and not any(n.get("@type") == "FAQPage" for n in data["@graph"]):
            qa = re.findall(r"<details><summary>(.*?)</summary>(.*?)</details>", sec.group(1), re.S)
            strip = lambda s: html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s))).strip()
            if qa:
                data["@graph"].append({"@type": "FAQPage", "@id": url + "#faq", "url": url,
                                       "mainEntity": [{"@type": "Question", "name": strip(q),
                                                       "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in qa]})
        new = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        write(rel, h[:m.start(1)] + new + h[m.end(1):])


# ---------------------------------------------------------------- 链接、sitemap、llms.txt
def wire_links():
    # 报价页规则说明末尾加一行文字链接（不带 id，不被脚本覆盖）
    h = read("price/index.html")
    if "/price/list/" not in h:
        h = re.sub(r'(<li id="ruleTimeLine">.*?</li>)', r'\1<li><a href="/price/list/">查看完整价目表（文字版）</a></li>', h, count=1)
        write("price/index.html", h)
    # 首页页脚备案号旁加“关于郑中”
    for rel, text, href in [("index.html", "关于郑中", "/about/"), ("en/index.html", "About", "/en/about/")]:
        h = read(rel)
        if f'href="{href}"' not in h:
            h = h.replace(f'{ICP}</a></p>', f'{ICP}</a> · <a href="{href}" style="color:inherit;text-decoration:none">{text}</a></p>', 1)
            write(rel, h)
    # sitemap
    s = read("sitemap.xml")
    today = "2026-12-07"
    def entry(loc, alts):
        a = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{p}" />' for h, p in alts)
        return f"  <url>\n    <loc>{SITE}{loc}</loc>{a}\n    <lastmod>{today}</lastmod>\n  </url>\n"
    about_alts = [("zh-CN", "/about/"), ("en", "/en/about/"), ("en-US", "/en/about/"), ("x-default", "/about/")]
    add = ""
    for loc, alts in [("/about/", about_alts), ("/en/about/", about_alts), ("/price/list/", [("zh-CN", "/price/list/")])]:
        if f"<loc>{SITE}{loc}</loc>" not in s:
            add += entry(loc, alts)
    if add:
        write("sitemap.xml", s.replace("</urlset>", add + "</urlset>"))
    # llms.txt
    t = read("llms.txt")
    if "/price/list/" not in t:
        t = t.replace("- [自助报价](https://zhengzhong.tech/price/)", "- [完整价目表（文字版）](https://zhengzhong.tech/price/list/)：一件代发、Y2、移仓、感谢信、仓储与增值服务单价\n- [自助报价](https://zhengzhong.tech/price/)")
        t = t.replace("## 联系", "## 公司\n\n- [关于郑中海外仓](https://zhengzhong.tech/about/)：品牌与运营公司、统一社会信用代码、备案号、仓网\n- [About Zhengzhong Fulfillment](https://zhengzhong.tech/en/about/)\n\n## 联系")
        write("llms.txt", t)


GUIDE_MODULES = ["guide_choose_warehouse", "guide_small_batch", "guide_fba_removal", "guide_choose_warehouse_en", "guide_small_batch_en", "guide_fba_removal_en"]

GUIDE_LANG = {
    "zh": dict(in_lang="zh-CN", home=("首页", "/"), parent=("一件代发", "/services/fulfillment/"),
               template="guides/fulfillment-quote-worksheet/index.html",
               card_end='</div><p style="margin-top:20px"><a href="/#services">查看官网原有全部服务</a></p></section>',
               llms_head="## 指南\n\n", llms_sep="："),
    "en": dict(in_lang="en-US", home=("Home", "/en/"), parent=("U.S. order fulfillment", "/en/services/fulfillment/"),
               template="en/services/fulfillment/index.html",
               card_end='</div><p style="margin-top:20px"><a href="/en/#services">Explore all existing services</a></p></section>',
               llms_head="## English\n\n", llms_sep=": "),
}


def build_guides():
    import sys, importlib
    sys.path.insert(0, str(ROOT / "tools"))
    for name in GUIDE_MODULES:
        build_guide(importlib.import_module(name))


def sitemap_entry(url, alternates, lastmod):
    alt = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{p}" />' for h, p in alternates)
    return f"  <url>\n    <loc>{url}</loc>{alt}\n    <lastmod>{lastmod}</lastmod>\n  </url>\n"


def build_guide(g):
    L = GUIDE_LANG[getattr(g, "LANG", "zh")]
    url = SITE + g.PATH
    parent_name, parent_path = getattr(g, "PARENT", L["parent"])
    alternates = getattr(g, "ALTERNATES", [(L["in_lang"], g.PATH)])
    qa = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g.FAQ]
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": g.TITLE, "description": g.DESC, "inLanguage": L["in_lang"],
         "isPartOf": {"@id": SITE + "/#website"}, "publisher": ORG_REF, "dateModified": g.UPDATED,
         "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "Article", "@id": url + "#article", "headline": g.H1, "description": g.DESC, "inLanguage": L["in_lang"],
         "mainEntityOfPage": {"@id": url + "#webpage"}, "author": ORG_REF, "publisher": ORG_REF,
         "datePublished": g.PUBLISHED, "dateModified": g.UPDATED},
        {"@type": "FAQPage", "@id": url + "#faq", "url": url, "mainEntity": qa},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L["home"][0], "item": SITE + L["home"][1]},
            {"@type": "ListItem", "position": 2, "name": parent_name, "item": SITE + parent_path},
            {"@type": "ListItem", "position": 3, "name": g.SHORT, "item": url}]},
    ]
    page = page_from_template(
        L["template"], lang=getattr(g, "LANG", "zh"), title=g.TITLE, description=g.DESC, path=g.PATH,
        alternates=alternates, graph=graph, main_html=g.render(),
        extra_css=".guide-table th,.guide-table td{min-width:90px;overflow-wrap:anywhere}")
    for old, new in getattr(g, "HEADER_REPLACE", []):  # 例如把语言切换链接指向对应语言的同一篇
        assert old in page
        page = page.replace(old, new)
    write(g.PATH.strip("/") + "/index.html", page)
    s = read("sitemap.xml")
    entry = sitemap_entry(url, alternates, g.UPDATED)
    m = re.search(r"  <url>\n    <loc>" + re.escape(url) + r"</loc>.*?</url>\n", s, re.S)
    s = s.replace(m.group(0), entry) if m else s.replace("</urlset>", entry + "</urlset>")
    write("sitemap.xml", s)
    service_file = parent_path.strip("/") + "/index.html"
    f = read(service_file)
    if g.PATH not in f:
        assert L["card_end"] in f
        write(service_file, f.replace(L["card_end"], f'<a href="{g.PATH}"><strong>{g.SHORT}</strong><span>{g.CARD} →</span></a>' + L["card_end"], 1))
    t = read("llms.txt")
    if g.PATH not in t:
        write("llms.txt", t.replace(L["llms_head"], f"{L['llms_head']}- [{g.H1}]({url}){L['llms_sep']}{g.LLMS_NOTE}\n", 1))


if __name__ == "__main__":
    build_price_list()
    build_guides()
    build_about()
    enrich_existing()
    wire_links()
    print("done")
