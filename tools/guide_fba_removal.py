"""答案页：亚马逊 FBA 退货（移除库存）到美国海外仓怎么处理、怎么收费（由 tools/build_seo_pages.py 调用）。"""
import html as h
from guide_small_batch import table

PATH = "/guides/fba-removal-to-us-warehouse/"
TITLE = "亚马逊 FBA 退货移除到美国海外仓：流程与费用怎么算｜郑中海外仓"
H1 = "亚马逊 FBA 退货移除到美国海外仓：流程与费用怎么算"
SHORT = "FBA 退货移除怎么算"
CARD = "流程与费用算例"
PARENT = ("移仓换标", "/services/inventory-transfer/")
LLMS_NOTE = "FBA 移除库存送到海外仓后的 7 步流程、收费项目和算例"
DESC = "亚马逊 FBA 库存移除（退货）后送到美国海外仓，怎么接收、质检、换标并发回 FBA：7 步流程、FBA 退货费、分拣、换标、拍照、销毁、装箱等收费项目，附 10 箱退货的算例和郑中海外仓价格。"
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-08"
EN_PATH = "/en/guides/fba-removal-to-us-warehouse/"
ALTERNATES = [("zh-CN", PATH), ("en", EN_PATH), ("en-US", EN_PATH), ("x-default", PATH)]

STEPS = [
    ("卖家建立移除订单", "在亚马逊卖家后台创建移除订单，把收货地址填为与仓库确认过的海外仓地址。"),
    ("仓库接收并登记", "仓库按箱接收，登记到货信息并反馈给卖家。"),
    ("卖家下达处理指令", "卖家确认到货信息，逐项说明哪些需要换标、哪些需要拍照或检查、哪些需要销毁。"),
    ("换标处理", "移除旧标签，贴新的 FBA 标签。"),
    ("装箱并回传数据", "按要求装箱打包，把箱数、件数等数据回传给卖家。"),
    ("卖家在亚马逊建立计划", "卖家在亚马逊创建补货计划，并提供箱唛。"),
    ("发回 FBA 重新上架", "货品发回 FBA，流程完成；不再发回的库存可以转为一件代发。"),
]

FEES = [
    ("FBA 退货费", "按箱，按单箱重量分档", "0–10 lb $3/箱；10.01–20 lb $5/箱；20.01–45 lb $10/箱"),
    ("FBA 退货分拣费", "按件", "$0.30/件"),
    ("FBA 换标 / 覆盖标签", "按个", "$1/个"),
    ("拍照", "按张", "$1/张"),
    ("检查货物包装及外观", "按个", "$2/个"),
    ("销毁处理", "按实际重量", "$1/kg，不设最低收费"),
    ("额外人工打包", "按箱", "$4/箱"),
    ("装箱人工", "按箱", "$6/箱"),
    ("外箱标签", "按张", "$1/张"),
]

EXAMPLE = [
    ("FBA 退货费", "10 箱，每箱不超过 10 lb：10 × $3", "$30.00"),
    ("退货分拣", "共 120 件：120 × $0.30", "$36.00"),
    ("拍照存档", "抽查拍照 20 张：20 × $1", "$20.00"),
    ("换标", "可售 100 件：100 × $1", "$100.00"),
    ("销毁", "不可售 20 件，约 8 kg：8 × $1", "$8.00"),
    ("装箱发回 FBA", "装 4 箱：4 × $6，外箱标签 4 × $1", "$28.00"),
]

FAQ = [
    ("FBA 退货可以直接移除到海外仓吗？", "可以。在亚马逊卖家后台创建移除订单，把收货地址填为海外仓地址即可。发货前请先和仓库确认实际收货地址、收货要求和处理指令。"),
    ("移除到海外仓要付哪些钱？", "分两部分：亚马逊收取的移除费，以亚马逊卖家后台当前费率为准；海外仓按实际操作收费，常见的有 FBA 退货费（按箱）、分拣（按件）、换标（按个）、拍照、检查、销毁和装箱等。"),
    ("郑中海外仓的 FBA 退货费怎么算？", "按箱并按单箱重量分档：0–10 lb $3/箱，10.01–20 lb $5/箱，20.01–45 lb $10/箱。分拣、换标等操作另计。"),
    ("不能再卖的退货怎么处理？", "可以选择销毁，郑中海外仓按实际重量 $1/kg 收费，不设最低收费；也可以按需拍照、检查后再决定处理方式。"),
    ("处理完的库存一定要发回 FBA 吗？", "不一定。可以换标后发回 FBA，也可以留在海外仓做一件代发，按一件代发的档位另行计费。"),
]


def render():
    steps = "".join(f"<li><strong>{h.escape(t)}</strong>{h.escape(d)}</li>" for t, d in STEPS)
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    return f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="面包屑导航"><a href="/">首页</a><span aria-hidden="true">/</span><a href="{PARENT[1]}">{PARENT[0]}</a><span aria-hidden="true">/</span><span aria-current="page">{SHORT}</span></nav>
    <div class="eyebrow">退货处理指南 · FBA</div>
    <h1>{H1}</h1>
    <p class="lead">亚马逊 FBA 的退货和滞销库存，可以通过移除订单送到美国海外仓，经过质检、换标后发回 FBA 重新上架，或者转为一件代发。海外仓的费用按实际操作分项计算：以郑中海外仓为例，FBA 退货费按箱 $3 起，分拣 $0.30/件，换标 $1/个。10 箱、120 件退货的算例合计约 $222，不含亚马逊移除费和运输费。</p>
    <div class="actions"><a class="button" href="#example">看 10 箱退货的算例</a><a class="button secondary" href="/price/list/">完整价目表</a></div>
  </div></div>
  <nav class="jump-links" aria-label="本页目录"><div class="container"><a href="#steps">7 步流程</a><a href="#fees">收费项目</a><a href="#example">算例</a><a href="#prepare">要准备什么</a><a href="#faq">常见问题</a></div></nav>
  <div class="container content">
    <article>
      <section id="steps">
        <h2>7 步流程：从移除订单到重新上架</h2>
        <ol class="steps">{steps}</ol>
        <p>郑中海外仓在退货开箱时可以拍照记录，并提供质检报告，方便追踪退货原因，也可用作平台纠纷的证据。</p>
      </section>
      <section id="fees">
        <h2>海外仓的收费项目</h2>
        <p>每一项的计费单位不同，不能直接加成一个“每件价格”。下表是郑中海外仓的公开单价。</p>
        {table("FBA 退货处理相关单价 · 美元", ["项目", "计费单位", "单价"], FEES)}
        <p>亚马逊的移除费以卖家后台当前费率为准，不在上表中。处理后留在仓内的库存按库龄计仓储费，0–30 天免租。</p>
      </section>
      <section id="example">
        <h2>算例：10 箱、120 件 FBA 退货</h2>
        <p>假设 10 箱退货、每箱不超过 10 lb、共 120 件。其中 100 件可售，需要换标后发回 FBA；20 件不可售，销毁处理。</p>
        {table("10 箱 FBA 退货的海外仓费用算例", ["项目", "怎么算", "金额"], EXAMPLE)}
        <p>合计约 $222，平均每件约 $1.85。不含亚马逊移除费、发回 FBA 的运输费和税费；实际费用以操作数量和系统记录为准。</p>
      </section>
      <section id="prepare">
        <h2>发货前要准备什么</h2>
        <ul>
          <li>移除订单号、预计箱数和件数。</li>
          <li>SKU 清单，以及哪些需要换标、哪些需要销毁或检查的处理指令。</li>
          <li>新的 FBA 标签文件，以及与 SKU 的对应关系。</li>
          <li>处理后的去向：发回 FBA，还是留仓做一件代发。</li>
        </ul>
        <p>标签和数量的核对方法，可以参考<a href="/guides/inventory-transfer-checklist/">美国库存移仓交接清单</a>。</p>
      </section>
      <section id="faq" class="faq">
        <h2>常见问题</h2>
        {faq}
      </section>
      <section id="next">
        <h2>下一步</h2>
        <p>想按自己的箱数和件数估算，可以用<a href="/price/">自助报价</a>，或联系团队：微信 zhengzhonghwc，邮箱 <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a>。</p>
        <p><small>更新日期：{UPDATED} · 审阅：郑中海外仓运营团队（河南郑中科技有限公司）。价格为仓内操作单价，核对日期 2026-11-06，最终以人工确认为准。 <a href="{EN_PATH}" lang="en">English version</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>相关资料</h2><p>本页数字来自郑中海外仓官网公开的价目表和服务说明，具体范围以实际方案确认。</p><ul><li><a href="/services/inventory-transfer/">美国库存移仓与换标</a></li><li><a href="/price/list/">完整价目表</a></li><li><a href="/guides/inventory-transfer-checklist/">美国库存移仓交接清单</a></li><li><a href="/guides/how-to-choose-us-warehouse/">美国海外仓怎么选</a></li><li><a href="/about/">关于郑中海外仓</a></li></ul></aside>
  </div>
</main>'''
