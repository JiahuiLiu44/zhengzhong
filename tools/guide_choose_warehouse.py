"""答案页：美国海外仓怎么选：10 项核对清单（由 tools/build_seo_pages.py 调用）。"""

PATH = "/guides/how-to-choose-us-warehouse/"
TITLE = "美国海外仓怎么选：10 项核对清单｜郑中海外仓"
H1 = "美国海外仓怎么选：10 项核对清单"
DESC = "中国跨境卖家选美国海外仓（一件代发）时要核对的 10 件事：仓库位置与自营/合作、计费单位、测品门槛、档位规则、库龄仓储费、系统对接、处理时效、特殊货物、增值服务和书面确认，附询问原话与郑中海外仓的对应答案。"
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-07"
EN_PATH = "/en/guides/how-to-choose-us-warehouse/"
ALTERNATES = [("zh-CN", PATH), ("en", EN_PATH), ("en-US", EN_PATH), ("x-default", PATH)]
SHORT = "美国海外仓怎么选"
CARD = "10 项核对清单"
LLMS_NOTE = "选仓要问的 10 件事及郑中的对应答案"

ITEMS = [
    ("仓库在哪里，收货地址以哪处为准",
     "仓库位置决定头程到仓距离和尾程配送区域。官网上的城市示意点不一定是收货地址，发货前要拿到确认过的收货仓和预约要求。",
     "请告诉我这批货实际收货的仓库地址、收货时间和预约方式。",
     "仓网为特拉华州两处自营仓（60 号仓、300 号仓），以及堪萨斯城和洛杉矶两处合作仓。具体收货仓和预约要求按每批货确认。"),
    ("是自营仓还是合作仓",
     "自营仓由服务商直接管理人员和流程；合作仓由第三方运营，出问题时的沟通链条更长。两者都能用，但要知道自己的货在哪一种仓里。",
     "我的货会放在你们自营的仓，还是合作仓？出现差异时由谁负责核对？",
     "特拉华两处为自营仓，堪萨斯城和洛杉矶为合作仓，报价时会说明货物在哪处操作。"),
    ("费用按什么单位计，哪些另算",
     "常见陷阱是把“每单处理费”当成“每单总价”。订单处理、续件、清点上架、仓储、耗材、尾程往往各有各的单位。",
     "请把订单处理、续件、上架、仓储、耗材和尾程分开报价，并写明各自的计费单位。",
     "订单处理费按单（普货 0–1 kg、日单量 0–49 单为 $0.80/单），续件 $0.30/件，清点上架按箱（$0–$2/箱），仓储按立方米/天，耗材按个，尾程另行核对。全部单价见完整价目表。"),
    ("小单量能不能做，测品门槛多少",
     "新品测试阶段每天几单到几十单，有的仓会设最低单量或收月费。",
     "每天 50 单以下能不能接？有没有最低单量、月费或开户费？",
     "日单量 0–49 单有单独的“测品”档位，普货 0–1 kg 订单处理费 $0.80/单。其他条件以人工确认为准。"),
    ("单量档位的临界值怎么算",
     "正好 50、100、500 单时按哪一档，会影响每单单价。",
     "单量正好卡在档位边界时，按高档还是低档计费？",
     "按较高数量档：正好 50 单进入 50–99 档，100 单进入 100–499 档，500 单进入 500+ 档。"),
    ("仓储费怎么收，有没有免租期",
     "慢动销商品的仓储费可能超过操作费。要问清是按体积还是按托、按天还是按月，以及库龄阶梯。",
     "仓储费按什么单位计？库龄多少天以内免租？之后每档多少钱？",
     "按库龄阶梯计费：0–30 天免租，31–90 天 $0.60/立方米/天，库龄越长单价越高，365 天以上 $2.00/立方米/天。"),
    ("订单系统怎么对接",
     "订单能否自动进入仓库系统，决定了你每天要不要手工导单，以及物流轨迹能否回传到店铺。",
     "你们用什么 WMS？能对接我的店铺或 ERP 吗？轨迹怎么回传？",
     "以领星 WMS 为主，同时支持极风系统，按客户业务流程匹配；具体对接方式和权限另行确认。"),
    ("订单处理时效怎么算",
     "“当天发货”和“24 小时内处理”含义不同，节假日和截单时间也要问清。",
     "订单处理时效是多少？是否按工作日计算？截单时间是几点？",
     "订单处理时效为 24 小时（工作日）；特殊渠道、异常处理和单询项目以人工确认为准。"),
    ("特殊货物能不能收",
     "带电、液体、大件或敏感货，各仓接收条件不同。只在报价器里选了“敏感货”不等于已被接收。",
     "我的商品属于什么货物类型？你们能否接收？有没有额外费用？",
     "敏感货在对应档位每单加 $0.10；能否接收需要提供商品资料后确认。"),
    ("增值服务价格是否公开，报价能否书面确认",
     "退货、换标、拍照、销毁等增值服务在出问题时才会用到，提前拿到价目表最省事。最终范围最好有书面确认。",
     "请给我完整的增值服务价目表，并把这次确认的服务范围和单价以书面形式发我。",
     "增值服务单价公开在完整价目表中，例如拍照 $1/张、FBA 换标/覆盖标签 $1/个、销毁 $1/kg 且不设最低收费。自助报价可以生成询价摘要，便于和团队书面核对。"),
]

FAQ = [
    ("选美国海外仓最先要问什么？", "先问三件事：货物实际放在哪处仓库（自营还是合作）、各项费用的计费单位、以及你的日单量能不能接。这三项决定了后面能否比较不同服务商的报价。"),
    ("海外仓的“每单价格”包含尾程运费吗？", "通常不包含。仓内订单处理费和尾程运费是两笔钱，续件、上架、仓储、耗材也常常另算。比较报价时要按同样的单位逐项对齐。"),
    ("每天只有几单，适合用海外仓吗？", "可以，但要选有小单量档位、没有高额月费的仓。以郑中海外仓为例，日单量 0–49 单有单独的测品档，普货 0–1 kg 订单处理费为 $0.80/单。"),
    ("自营仓和合作仓哪个好？", "各有用途。自营仓的人员和流程由服务商直接管理，沟通链条短；合作仓能扩大覆盖范围。关键是报价时说清楚货物在哪里、出现差异由谁负责。"),
    ("美东特拉华的海外仓有什么特点？", "特拉华靠近美国东北部人口密集地区。特拉华州不征收州及地方销售税；具体业务仍可能涉及其他税费和目的地规则，按实际交易核定。"),
]


def render():
    import html as h
    short = ["仓库位置", "自营还是合作", "计费单位", "测品门槛", "档位规则", "仓储费", "系统对接", "处理时效", "特殊货物", "增值服务与书面确认"]
    toc = "".join(f'<a href="#item{i+1}">{h.escape(t)}</a>' for i, t in enumerate(short))
    summary_rows = "".join(f'<tr><th scope="row">{i+1}. {h.escape(t)}</th><td>{h.escape(z)}</td></tr>' for i, (t, _, _, z) in enumerate(ITEMS))
    items = "".join(f'''
      <section id="item{i+1}">
        <h2>{i+1}. {h.escape(t)}</h2>
        <p>{h.escape(why)}</p>
        <p><strong>怎么问：</strong>“{h.escape(ask)}”</p>
        <p><strong>郑中海外仓的答案：</strong>{h.escape(ans)}</p>
      </section>''' for i, (t, why, ask, ans) in enumerate(ITEMS))
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    main = f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="面包屑导航"><a href="/">首页</a><span aria-hidden="true">/</span><a href="/services/fulfillment/">一件代发</a><span aria-hidden="true">/</span><span aria-current="page">美国海外仓怎么选</span></nav>
    <div class="eyebrow">选仓指南 · 一件代发</div>
    <h1>{H1}</h1>
    <p class="lead">选美国海外仓，先核对 10 件事：仓库位置、自营还是合作、计费单位、测品门槛、档位规则、仓储费、系统对接、处理时效、特殊货物和增值服务价格。最常见的误判是把仓内“每单处理费”当成含尾程的总价。下面每一项都给出可以直接发给服务商的问题，以及郑中海外仓自己的答案，供对照。</p>
    <div class="actions"><a class="button" href="#summary">看总览表</a><a class="button secondary" href="/price/list/">郑中完整价目表</a></div>
  </div></div>
  <nav class="jump-links" aria-label="本页目录"><div class="container"><a href="#summary">总览</a>{toc}<a href="#faq">常见问题</a></div></nav>
  <div class="container content">
    <article>
      <section id="summary">
        <h2>10 项核对总览</h2>
        <div class="table-wrap" tabindex="0" role="region" aria-label="10 项核对总览"><table class="guide-table"><thead><tr><th scope="col">核对项</th><th scope="col">郑中海外仓的答案</th></tr></thead><tbody>{summary_rows}</tbody></table></div>
      </section>{items}
      <section id="faq" class="faq">
        <h2>常见问题</h2>
        {faq}
      </section>
      <section id="next">
        <h2>下一步</h2>
        <p>把商品资料、打包后重量尺寸、日单量和到仓计划整理好，可以用<a href="/guides/fulfillment-quote-worksheet/">一件代发询价对照表</a>同时向几家服务商询价。想先估算郑中海外仓的费用，可以用<a href="/price/">自助报价</a>，或联系团队：微信 zhengzhonghwc，邮箱 <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a>。</p>
        <p><small>更新日期：{UPDATED} · 审阅：郑中海外仓运营团队（河南郑中科技有限公司）。价格为仓内操作单价，核对日期 2026-11-06，最终以人工确认为准。 <a href="{EN_PATH}" lang="en">English version</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>相关资料</h2><p>本页答案依据郑中海外仓官网公开的服务说明和价目表整理，具体范围以实际方案确认。</p><ul><li><a href="/services/fulfillment/">美国海外仓一件代发</a></li><li><a href="/price/list/">完整价目表</a></li><li><a href="/guides/fulfillment-quote-worksheet/">一件代发询价对照表</a></li><li><a href="/guides/inventory-transfer-checklist/">美国库存移仓交接清单</a></li><li><a href="/about/">关于郑中海外仓</a></li></ul></aside>
  </div>
</main>'''
    return main
