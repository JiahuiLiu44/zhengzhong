"""答案页：小单量测品用美国海外仓，每天几单怎么算（由 tools/build_seo_pages.py 调用）。"""
import html as h

PATH = "/guides/small-batch-testing-us-warehouse/"
TITLE = "小单量测品用美国海外仓：每天几单怎么算费用｜郑中海外仓"
H1 = "小单量测品用美国海外仓：每天几单怎么算费用"
SHORT = "小单量测品怎么算"
CARD = "每天几单的费用算法"
LLMS_NOTE = "日单量 0–49 单测品档的费用算法、体积重和例子"
DESC = "新品测试阶段每天只有几单到几十单，用美国海外仓一件代发怎么算钱：测品档订单处理费、续件、体积重、上架、免租期和耗材的计算方法，附每天 20 单的算例和郑中海外仓价格。"
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-08"
EN_PATH = "/en/guides/small-batch-testing-us-warehouse/"
ALTERNATES = [("zh-CN", PATH), ("en", EN_PATH), ("en-US", EN_PATH), ("x-default", PATH)]

TRIAL = [("0–1 kg", "$0.80"), ("1–2 kg", "$1.00"), ("2–5 kg", "$1.50"), ("5–10 kg", "$2.00"), ("10–15 kg", "$2.50"), ("15–22 kg", "$3.00")]

EXAMPLE = [
    ("订单处理费", "20 单 × $0.80（普货，0–1 kg）", "$16.00", "按单"),
    ("续件费", "其中 4 单各多 1 件：4 × $0.30", "$1.20", "按件，第 2 件起"),
    ("清点上架费", "到仓 6 箱，每箱 1 个 SKU：6 × $0", "$0.00", "按箱，只在到仓时发生一次"),
    ("仓储费", "库存在 30 天内卖完", "$0.00", "按立方米/天，0–30 天免租"),
    ("耗材", "使用客户自备包装", "$0.00", "按个；用仓库纸箱或气泡袋另计"),
]

FAQ = [
    ("每天只有几单，能用美国海外仓吗？", "可以。郑中海外仓日单量 0–49 单有单独的测品档，普货 0–1 kg 订单处理费为 $0.80/单。是否有其他条件，以人工确认为准。"),
    ("测品档和大单量档差多少？", "以普货 0–1 kg 为例，0–49 单/天为 $0.80/单，500 单以上为 $0.65/单，每单差 $0.15。2 kg 以上的重量段，各档价格相同。"),
    ("每单 $0.80 包含尾程运费吗？", "不包含。$0.80 是仓内订单处理费，对应订单处理、扫码验货、打包和扫码出库。尾程运费、续件、上架、仓储和耗材另计。"),
    ("轻但体积大的商品按什么重量算？", "取体积重和实际重量中的较大值。体积重 = 长 × 宽 × 高（cm）÷ 6000，或长 × 宽 × 高（inch）÷ 167。订单处理费按打包后的包裹总重量计费。"),
    ("测品期间库存放多久不收仓储费？", "库龄 0–30 天免租；31–90 天为 $0.60/立方米/天，库龄越长单价越高。小批量备货、30 天内卖完，就不产生仓储费。"),
]


def table(caption, head, rows):
    th = "".join(f'<th scope="col">{h.escape(c)}</th>' for c in head)
    body = "".join("<tr>" + f'<th scope="row">{h.escape(r[0])}</th>' + "".join(f"<td>{h.escape(c)}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{h.escape(caption)}"><table class="guide-table"><caption>{h.escape(caption)}</caption><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def render():
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    return f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="面包屑导航"><a href="/">首页</a><span aria-hidden="true">/</span><a href="/services/fulfillment/">一件代发</a><span aria-hidden="true">/</span><span aria-current="page">{SHORT}</span></nav>
    <div class="eyebrow">测品指南 · 一件代发</div>
    <h1>{H1}</h1>
    <p class="lead">每天只有几单到几十单，也可以用美国海外仓做一件代发。以郑中海外仓为例，日单量 0–49 单属于测品档，普货 0–1 kg 订单处理费 $0.80/单；每天 20 单、30 天内卖完的情况下，仓内费用约为每天 $17，不含头程和尾程运费。下面把每一项怎么算拆开说明。</p>
    <div class="actions"><a class="button" href="#example">看每天 20 单的算例</a><a class="button secondary" href="/price/">自助报价</a></div>
  </div></div>
  <nav class="jump-links" aria-label="本页目录"><div class="container"><a href="#rates">测品档价格</a><a href="#weight">按什么重量算</a><a href="#example">算例</a><a href="#other">另计项目</a><a href="#tips">测品期省钱要点</a><a href="#faq">常见问题</a></div></nav>
  <div class="container content">
    <article>
      <section id="rates">
        <h2>测品档价格：日单量 0–49 单</h2>
        <p>订单处理费按日单量档位和包裹重量计费。下表是普货在测品档的价格，对应订单处理、扫码验货、打包和扫码出库。日单量正好 50 单时进入 50–99 档。</p>
        {table("测品档普货订单处理费 · 美元／单", ["包裹重量", "0–49 单/天"], TRIAL)}
        <p>敏感货在对应档位每单加 $0.10，能否接收需要提供商品资料后确认。其他档位和全部单价见<a href="/price/list/">完整价目表</a>。</p>
      </section>
      <section id="weight">
        <h2>按什么重量算：别忽略体积重</h2>
        <p>订单处理费按单个订单打包后的包裹总重量计费，一票多 SKU 也按打包后总重量计。抛货取体积重和实际重量中的较大值：</p>
        <ul><li>体积重 = 长 × 宽 × 高（cm）÷ 6000</li><li>或 长 × 宽 × 高（inch）÷ 167</li></ul>
        <div class="note"><p>例如商品实重 0.6 kg，包装后尺寸 30 × 20 × 15 cm，体积重为 9000 ÷ 6000 = 1.5 kg，按 1–2 kg 档计费（测品档 $1.00/单），而不是 0–1 kg 档的 $0.80/单。测品前先量好包装尺寸，可以避免低估费用。</p></div>
      </section>
      <section id="example">
        <h2>算例：每天 20 单，30 天内卖完</h2>
        <p>假设普货、包裹 0–1 kg，每天 20 单，其中 4 单是一单 2 件；首批 6 箱到仓，每箱只有 1 个 SKU，库存 30 天内卖完，使用自备包装。</p>
        {table("每天 20 单的仓内费用算例", ["项目", "怎么算", "金额", "计费单位"], EXAMPLE)}
        <p>合计：每天约 $17.20 的仓内费用，平均每单约 $0.86。这里不含头程、尾程运费和税费；实际费用以订单数据和系统记录为准。</p>
      </section>
      <section id="other">
        <h2>哪些费用另计</h2>
        <ul>
          <li><strong>续件</strong>：同一订单第 2 件起 $0.30/件。</li>
          <li><strong>清点上架</strong>：按箱计，单箱 1 个 SKU 为 $0，2–5 个 SKU 为 $1/箱，超过 5 个为 $2/箱。</li>
          <li><strong>仓储</strong>：库龄 0–30 天免租，31–90 天 $0.60/立方米/天，91–120 天 $0.80，121–180 天 $1.00，181–365 天 $1.50，365 天以上 $2.00。</li>
          <li><strong>耗材</strong>：气泡袋 $0.50/个，普通邮寄胶袋 30×40 $0.50/个，小纸箱 $3/个。</li>
          <li><strong>尾程运费</strong>：按渠道、目的地和包裹数据另行核对。</li>
        </ul>
      </section>
      <section id="tips">
        <h2>测品期省钱要点</h2>
        <ol class="steps">
          <li><strong>小批量备货</strong>按 30 天内能卖完的量发货，可以不产生仓储费。</li>
          <li><strong>一箱只装一个 SKU</strong>单箱 1 个 SKU 不收清点上架费；混装 2–5 个 SKU 为 $1/箱。</li>
          <li><strong>先量包装尺寸</strong>体积重可能让订单进入更高的重量段。</li>
          <li><strong>自备合适包装</strong>如果商品不需要在仓库重新包装，可以减少耗材费。</li>
          <li><strong>单量上来后再谈档位</strong>日单量到 50、100、500 单时，0–2 kg 的单价会自动降档。</li>
        </ol>
      </section>
      <section id="faq" class="faq">
        <h2>常见问题</h2>
        {faq}
      </section>
      <section id="next">
        <h2>下一步</h2>
        <p>选仓时还要核对哪些事项，可以看<a href="/guides/how-to-choose-us-warehouse/">美国海外仓怎么选：10 项核对清单</a>。想按自己的重量和单量估算，可以用<a href="/price/">自助报价</a>，或联系团队：微信 zhengzhonghwc，邮箱 <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a>。</p>
        <p><small>更新日期：{UPDATED} · 审阅：郑中海外仓运营团队（河南郑中科技有限公司）。价格为仓内操作单价，核对日期 2026-11-06，最终以人工确认为准。 <a href="{EN_PATH}" lang="en">English version</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>相关资料</h2><p>本页数字来自郑中海外仓官网公开的价目表和报价规则，具体范围以实际方案确认。</p><ul><li><a href="/services/fulfillment/">美国海外仓一件代发</a></li><li><a href="/price/list/">完整价目表</a></li><li><a href="/guides/how-to-choose-us-warehouse/">美国海外仓怎么选</a></li><li><a href="/guides/fulfillment-quote-worksheet/">一件代发询价对照表</a></li><li><a href="/about/">关于郑中海外仓</a></li></ul></aside>
  </div>
</main>'''
