"""English answer page: Amazon FBA removals to a U.S. warehouse — process and fees."""
import html as h
from guide_small_batch import table

LANG = "en"
PATH = "/en/guides/fba-removal-to-us-warehouse/"
ZH_PATH = "/guides/fba-removal-to-us-warehouse/"
ALTERNATES = [("zh-CN", ZH_PATH), ("en", PATH), ("en-US", PATH), ("x-default", ZH_PATH)]
HEADER_REPLACE = [('href="/services/fulfillment/" lang="zh-CN"', f'href="{ZH_PATH}" lang="zh-CN"')]
PARENT = ("Inventory transfer & relabeling", "/en/services/inventory-transfer/")
TITLE = "Amazon FBA Removals to a U.S. Warehouse: Process and Fees | Zhengzhong Fulfillment"
H1 = "Amazon FBA removals to a U.S. warehouse: process and fees"
SHORT = "FBA removal costs"
CARD = "Process and worked example"
LLMS_NOTE = "the 7-step FBA removal and relabel process, fee items and a 10-carton example"
DESC = "How Amazon FBA removal orders and returns are received, inspected, relabeled and sent back to FBA from a U.S. warehouse: the 7-step process, FBA return fees, sorting, relabeling, photos, disposal and packing charges, with a 10-carton example at Zhengzhong Fulfillment rates."
UPDATED = "2026-12-08"
PUBLISHED = "2026-12-08"

STEPS = [
    ("Create a removal order", "Create a removal order in Amazon Seller Central, using the warehouse address confirmed with the team."),
    ("Warehouse receives and logs", "The warehouse receives the cartons, logs the arrival and reports back to the seller."),
    ("Seller sends instructions", "The seller confirms the arrival and states which items to relabel, photograph, inspect or dispose of."),
    ("Relabeling", "Old labels are removed and new FBA labels applied."),
    ("Packing and data return", "Goods are packed into cartons, and carton and item counts are sent back to the seller."),
    ("Seller creates an Amazon shipment plan", "The seller creates the inbound plan in Amazon and supplies the carton labels."),
    ("Back to FBA", "Goods are shipped back to FBA for resale. Inventory not returned to FBA can move to fulfillment from the warehouse."),
]

FEES = [
    ("FBA return handling", "Per carton, by carton weight", "0–10 lb $3; 10.01–20 lb $5; 20.01–45 lb $10 per carton"),
    ("FBA return sorting", "Per item", "$0.30 per item"),
    ("FBA relabeling / label covering", "Per label", "$1 each"),
    ("Photos", "Per photo", "$1 each"),
    ("Packaging and appearance check", "Per item", "$2 each"),
    ("Disposal", "By actual weight", "$1 per kg, no minimum"),
    ("Extra manual packing", "Per carton", "$4 per carton"),
    ("Carton packing labor", "Per carton", "$6 per carton"),
    ("Carton label", "Per label", "$1 each"),
]

EXAMPLE = [
    ("FBA return handling", "10 cartons, each up to 10 lb: 10 × $3", "$30.00"),
    ("Sorting", "120 items: 120 × $0.30", "$36.00"),
    ("Photos", "20 spot-check photos: 20 × $1", "$20.00"),
    ("Relabeling", "100 sellable items: 100 × $1", "$100.00"),
    ("Disposal", "20 unsellable items, about 8 kg: 8 × $1", "$8.00"),
    ("Packing back to FBA", "4 cartons: 4 × $6, plus 4 carton labels × $1", "$28.00"),
]

FAQ = [
    ("Can FBA inventory be removed directly to a third-party warehouse?", "Yes. Create a removal order in Amazon Seller Central and enter the warehouse address. Before shipping, confirm the receiving address, receiving requirements and handling instructions with the warehouse."),
    ("What does a removal to a warehouse cost?", "Two parts: Amazon's removal fee, at the current rate shown in Seller Central, and the warehouse's handling charges, which typically include return handling per carton, sorting per item, relabeling per label, photos, inspection, disposal and packing."),
    ("How are FBA return handling fees calculated at Zhengzhong Fulfillment?", "Per carton, by carton weight: 0–10 lb $3, 10.01–20 lb $5, 20.01–45 lb $10. Sorting and relabeling are billed separately."),
    ("What happens to unsellable returns?", "They can be disposed of at $1 per kg by actual weight, with no minimum charge, or photographed and inspected first before you decide."),
    ("Must processed inventory go back to FBA?", "No. It can be relabeled and sent back to FBA, or kept in the warehouse for order fulfillment, billed at the fulfillment tier rates."),
]


def render():
    steps = "".join(f"<li><strong>{h.escape(t)}</strong>{h.escape(d)}</li>" for t, d in STEPS)
    faq = "".join(f"<details><summary>{h.escape(q)}</summary><p>{h.escape(a)}</p></details>" for q, a in FAQ)
    return f'''<main id="main">
  <div class="hero"><div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="/en/">Home</a><span aria-hidden="true">/</span><a href="{PARENT[1]}">{h.escape(PARENT[0])}</a><span aria-hidden="true">/</span><span aria-current="page">{SHORT}</span></nav>
    <div class="eyebrow">Returns guide · FBA</div>
    <h1>{H1}</h1>
    <p class="lead">Amazon FBA returns and slow-moving stock can be sent to a U.S. warehouse with a removal order, inspected and relabeled there, then sent back to FBA for resale or kept for order fulfillment. Warehouse charges are billed per operation: at Zhengzhong Fulfillment, FBA return handling starts at $3 per carton, sorting is $0.30 per item and relabeling $1 per label. A 10-carton, 120-item example comes to about $222, excluding Amazon's removal fee and shipping.</p>
    <div class="actions"><a class="button" href="#example">See the 10-carton example</a><a class="button secondary" href="/en/price/">Get an estimate</a></div>
  </div></div>
  <nav class="jump-links" aria-label="On this page"><div class="container"><a href="#steps">7-step process</a><a href="#fees">Fee items</a><a href="#example">Example</a><a href="#prepare">What to prepare</a><a href="#faq">FAQ</a></div></nav>
  <div class="container content">
    <article>
      <section id="steps">
        <h2>The 7-step process, from removal order to resale</h2>
        <ol class="steps">{steps}</ol>
        <p>Zhengzhong Fulfillment can photograph returns as they are opened and provide an inspection report, which helps trace return reasons and can serve as evidence in marketplace disputes.</p>
      </section>
      <section id="fees">
        <h2>Warehouse fee items</h2>
        <p>Each item has its own billing unit, so they cannot be added into one per-item price. The table lists Zhengzhong Fulfillment's published rates.</p>
        {table("FBA return handling rates · USD", ["Item", "Billing unit", "Rate"], FEES)}
        <p>Amazon's removal fee follows the current rate in Seller Central and is not included above. Inventory kept in the warehouse afterwards is charged storage by inventory age, with days 0–30 free.</p>
      </section>
      <section id="example">
        <h2>Example: 10 cartons, 120 FBA returns</h2>
        <p>Assume 10 cartons of returns, each up to 10 lb, 120 items in total. 100 items are sellable and go back to FBA after relabeling; 20 are unsellable and disposed of.</p>
        {table("Warehouse cost example for 10 cartons of FBA returns", ["Item", "Calculation", "Amount"], EXAMPLE)}
        <p>Total: about $222, or about $1.85 per item. This excludes Amazon's removal fee, shipping back to FBA and taxes; actual fees follow handled quantities and system records.</p>
      </section>
      <section id="prepare">
        <h2>What to prepare before shipping</h2>
        <ul>
          <li>The removal order ID and expected carton and item counts.</li>
          <li>A SKU list with instructions: which items to relabel, dispose of or inspect.</li>
          <li>New FBA label files and their mapping to SKUs.</li>
          <li>Where processed goods go next: back to FBA, or kept for fulfillment.</li>
        </ul>
      </section>
      <section id="faq" class="faq">
        <h2>Frequently asked questions</h2>
        {faq}
      </section>
      <section id="next">
        <h2>Next step</h2>
        <p>To estimate with your own carton and item counts, use the <a href="/en/price/">online estimate</a> or contact <a href="mailto:shiyi@zhengzhong.tech">shiyi@zhengzhong.tech</a> (WeChat: zhengzhonghwc).</p>
        <p><small>Updated {UPDATED} · Reviewed by the Zhengzhong Fulfillment operations team (Henan Zhengzhong Technology Co., Ltd.). Prices are in-warehouse unit rates in USD, checked 2026-11-06; final fees are confirmed by the team. <a href="{ZH_PATH}" lang="zh-CN">中文版</a></small></p>
      </section>
    </article>
    <aside class="sidebar"><h2>Related</h2><p>Figures on this page come from Zhengzhong Fulfillment's published rates and service pages. Actual scope is confirmed per project.</p><ul><li><a href="/en/services/inventory-transfer/">Inventory transfer &amp; relabeling</a></li><li><a href="/en/guides/how-to-choose-us-warehouse/">How to choose a U.S. warehouse</a></li><li><a href="/en/price/">Online estimate</a></li><li><a href="/en/about/">About Zhengzhong Fulfillment</a></li></ul></aside>
  </div>
</main>'''
