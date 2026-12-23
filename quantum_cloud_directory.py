"""Quantum cloud directory for PhotonDispatch.

Static HTML is generated from content/quantum_cloud_directory.json.
Filters and the shortlist are progressive enhancement in assets/directory.js.
"""
import json
import os

DATA_PATH = os.path.join("content", "quantum_cloud_directory.json")
PAGE_PATH = "quantum-cloud-directory/index.html"
VERIFIED = "2026-12-23"


def load():
    with open(DATA_PATH, encoding="utf-8") as fh:
        return json.load(fh)


def _src_map(data):
    return {s["id"]: s for s in data["sources"]}


def _cite(ids, srcs, esc):
    links = []
    for i in ids:
        s = srcs[i]
        links.append(f'<a href="{esc(s["url"])}" rel="noopener">{esc(s["title"])}</a>')
    return "; ".join(links)


def _free_yes(p):
    return p["free"] in ("yes", "limited", "trial")


def directory_link(depth_prefix, label="Quantum cloud directory"):
    return f'<a href="{depth_prefix}quantum-cloud-directory/">{label}</a>'


def relevant_article(a):
    """Hardware stories, plus news whose title or summary is about cloud QPU access."""
    if a.get("cat") == "hardware":
        return True
    blob = (a.get("title", "") + " " + a.get("summary", "")).lower()
    keys = (
        "cloud access", "ibm quantum", "aws braket", "azure quantum",
        "quantinuum", "ionq", "rigetti", "iqm", "quera", "pasqal",
        "d-wave", "leap", "qpu", "nighthawk", "heron", "helios",
        "cepheus", "emerald", "advantage2",
    )
    return any(k in blob for k in keys)


def article_callout():
    return (
        '<aside class="compare qcd-callout"><h2>Cloud hardware</h2>'
        "<p>To compare processors you can actually run jobs on, including published qubit counts, "
        "cloud paths, billing units and a 1,000-shot sample cost where the bill is shot-based, see the "
        '<a href="../quantum-cloud-directory/">quantum cloud directory</a>.</p></aside>'
    )


def hub_callout():
    return (
        '<p class="follow">Cloud access, billing units and published qubit counts for machines you can '
        'book today are collected in the <a href="../quantum-cloud-directory/">quantum cloud directory</a>.</p>'
    )


def build(page, esc, SITE_URL, crumbs_html, crumb_ld, asset_ver="7"):
    data = load()
    srcs = _src_map(data)
    procs = data["processors"]
    n = len(procs)
    url = SITE_URL + "/quantum-cloud-directory/"
    nav = crumbs_html([("../index.html", "Home"), (None, "Quantum cloud directory")])
    bld = crumb_ld([
        (SITE_URL + "/", "Home"),
        (url, "Quantum cloud directory"),
    ])
    ld = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": "Quantum cloud directory",
        "url": url,
        "applicationCategory": "ReferenceApplication",
        "operatingSystem": "Any",
        "isAccessibleForFree": True,
        "dateModified": data["verified"],
        "description": (
            "A sourced comparison of quantum processors that can be reached through public cloud services, "
            "with modality, published qubit counts, access paths, billing units and sample costs."
        ),
        "publisher": {"@type": "Organization", "name": "PhotonDispatch", "url": SITE_URL + "/"},
    }

    rows = []
    cards = []
    for p in procs:
        clouds = " ".join(p["clouds"])
        sample = p.get("sample_usd")
        sample_attr = "" if sample is None else f' data-sample="{sample}"'
        pick = (
            f'<label class="qcd-pick"><input type="checkbox" name="pick" value="{esc(p["id"])}">'
            f'<span class="vh">Add {esc(p["name"])} to shortlist</span></label>'
        )
        rows.append(
            f'<tr class="qcd-row" id="{esc(p["id"])}" data-id="{esc(p["id"])}" '
            f'data-modality="{esc(p["modality"])}" data-paradigm="{esc(p["paradigm"])}" '
            f'data-clouds="{esc(clouds)}" data-free="{esc(p["free"])}" data-qubits="{p["qubits"]}"'
            f'{sample_attr}>'
            f"<td>{pick}</td>"
            f'<th scope="row"><a href="#{esc(p["id"])}">{esc(p["name"])}</a>'
            f'<div class="meta">{esc(p["vendor"])}</div></th>'
            f'<td>{esc(p["modality_label"])}<div class="meta">{esc(p["paradigm_label"])}</div></td>'
            f'<td>{esc(p["qubits_label"])}</td>'
            f'<td>{esc(", ".join(p["cloud_labels"]))}</td>'
            f'<td>{esc(p["free_label"])}</td>'
            f'<td>{esc(p["billing_unit"])}</td>'
            f'<td>{esc(p["sample_label"])}</td>'
            f"</tr>"
        )
        src_html = _cite(p["sources"], srcs, esc)
        extra = f'<p>{esc(p["azure_sample"])}</p>' if p.get("azure_sample") else ""
        cards.append(
            f'<article class="qcd-card" data-id="{esc(p["id"])}" data-modality="{esc(p["modality"])}" '
            f'data-paradigm="{esc(p["paradigm"])}" data-clouds="{esc(clouds)}" data-free="{esc(p["free"])}" '
            f'data-qubits="{p["qubits"]}">'
            f'<header><label class="qcd-pick"><input type="checkbox" name="pick-card" value="{esc(p["id"])}"> '
            f'Shortlist</label><h3>{esc(p["name"])}</h3>'
            f'<p class="meta">{esc(p["vendor"])} · {esc(p["modality_label"])} · {esc(p["paradigm_label"])}</p></header>'
            f"<dl>"
            f"<div><dt>Published qubits</dt><dd>{esc(p['qubits_label'])}. {esc(p['qubits_note'])}</dd></div>"
            f"<div><dt>Cloud access</dt><dd>{esc(p['access'])}</dd></div>"
            f"<div><dt>Free or paid</dt><dd>{esc(p['price'])}</dd></div>"
            f"<div><dt>Billing unit</dt><dd>{esc(p['billing_unit'])}</dd></div>"
            f"<div><dt>Sample cost</dt><dd>{esc(p['sample_detail'])}</dd></div>"
            f"</dl>{extra}"
            f'<p class="meta">Sources: {src_html}</p>'
            f"</article>"
        )

    omitted = "".join(f"<li>{esc(x)}</li>" for x in data["omitted"])
    source_lis = "".join(
        f'<li id="src-{esc(s["id"])}"><a href="{esc(s["url"])}" rel="noopener">{esc(s["title"])}</a></li>'
        for s in data["sources"]
    )
    payload = json.dumps(
        {
            "verified": data["verified"],
            "processors": [
                {
                    "id": p["id"],
                    "name": p["name"],
                    "vendor": p["vendor"],
                    "modality": p["modality_label"],
                    "paradigm": p["paradigm_label"],
                    "qubits": p["qubits_label"],
                    "clouds": ", ".join(p["cloud_labels"]),
                    "free": p["free_label"],
                    "billing": p["billing_unit"],
                    "price": p["price"],
                    "sample": p["sample_label"],
                    "sample_detail": p["sample_detail"],
                }
                for p in procs
            ],
        },
        ensure_ascii=False,
    )

    body = f"""<div class="w qcd">
{nav}
<p class="byline">By <a rel="author" href="../about.html">PhotonDispatch Staff</a></p>
<h1>Quantum cloud directory</h1>
<p class="lede"><strong>Short answer:</strong> This page lists {n} quantum processors that public cloud services currently let customers submit jobs to. Each row gives the hardware modality, the published programmable or device qubit count, the cloud path, whether any free hardware route exists, the billing unit, and a sample cost where that unit can be applied to the same small job. Specs and prices were checked on {esc(data["verified_label"])} against the provider pages cited below. There is no overall score.</p>
<p class="meta">Last verified <time datetime="{esc(data["verified"])}">{esc(data["verified_label"])}</time>. Device lists and prices change. Recheck the linked provider page before you book time.</p>

<section class="qcd-help" id="how-to-read">
<h2>How to read the table</h2>
<p>A processor is included only if a public cloud device list, provider target list, or vendor cloud page showed it as reachable, not merely announced. Roadmap machines are listed at the bottom as omitted.</p>
<p>Qubit counts are the vendor’s published programmable or device counts. IBM distinguishes programmable qubits from physical qubits. D-Wave’s annealer count is not comparable to a gate-model register. QuEra Aquila and Pasqal Fresnel are programmed as analog or pulse devices, so a gate-circuit shot is the wrong unit for those rows.</p>
<p>Free means a documented no-charge hardware route, not a free simulator. IBM Open Plan, IQM Resonance Starter, and D-Wave LaunchPad are limited. AWS Braket’s free tier covers simulators, not QPUs. Azure Quantum partner hardware is billed by the hardware provider.</p>
</section>

<section class="qcd-help" id="worked-example">
<h2>Worked example: 1,000 shots of a Bell pair</h2>
<p>Take a two-qubit circuit that prepares a Bell pair and measure both qubits, repeated 1,000 times. On Amazon Braket the on-demand bill is the $0.30 task fee plus 1,000 times the device’s per-shot price, and the per-shot price does not change with gate count. Using the rates on the Braket pricing page checked on {esc(data["verified_label"])}:</p>
<ul>
<li>Rigetti Cepheus: $0.30 + 1,000 × $0.000425 = $0.725, shown as $0.73.</li>
<li>IQM Garnet: $0.30 + 1,000 × $0.00145 = $1.75.</li>
<li>IQM Emerald: $0.30 + 1,000 × $0.00160 = $1.90.</li>
<li>AQT IBEX-Q1: $0.30 + 1,000 × $0.02350 = $23.80.</li>
<li>IonQ Forte: $0.30 + 1,000 × $0.08 = $80.30, without error mitigation. Braket requires at least 2,500 shots if IonQ error mitigation is on.</li>
</ul>
<p>QuEra Aquila cannot run that Bell circuit. Using Braket’s shot definition for Aquila, 1,000 analog shots cost $0.30 + 1,000 × $0.01 = $10.30.</p>
<p>IBM does not bill by the shot. Pay-As-You-Go starts at $96 per minute, which is $1.60 for one billed second. The Open Plan is free for up to 10 minutes of runtime in a 28-day window, so a short Bell job can cost nothing if it fits in that allowance.</p>
<p>Azure IonQ bills gate-shots and applies a per-program minimum. For a tiny circuit the minimum is the figure that matters: $25.79 on Forte with error mitigation off, or $168.20 with the default mitigation on. Azure Rigetti bills job execution time at $0.02 per 10 milliseconds. Pasqal bills QPU-hours. Quantinuum bills Hardware Quantum Credits; Azure’s H2 formula gives 11.2 HQC for 1,000 shots under the assumptions in the H2 card, and the pay-as-you-go dollar rate is not published.</p>
<p>Those figures are illustrations from published rates, not quotes. Queue time, compilation, error mitigation and taxes can change the invoice.</p>
</section>

<form class="qcd-filters" id="qcd-filters" hidden>
<fieldset>
<legend>Filter processors</legend>
<div class="qcd-filter-grid">
<label>Modality
<select name="modality" id="qcd-modality">
<option value="">All modalities</option>
<option value="superconducting">Superconducting</option>
<option value="trapped-ion">Trapped ion</option>
<option value="neutral-atom">Neutral atom</option>
<option value="annealer">Annealer</option>
</select></label>
<label>Programming model
<select name="paradigm" id="qcd-paradigm">
<option value="">All models</option>
<option value="gate">Gate model</option>
<option value="analog">Analog or pulse</option>
<option value="annealing">Annealing</option>
</select></label>
<label>Cloud
<select name="cloud" id="qcd-cloud">
<option value="">All clouds</option>
<option value="ibm">IBM Quantum</option>
<option value="braket">AWS Braket</option>
<option value="azure">Azure Quantum</option>
<option value="quantinuum">Quantinuum Nexus</option>
<option value="iqm">IQM Resonance</option>
<option value="leap">D-Wave Leap</option>
</select></label>
<label>Free hardware route
<select name="free" id="qcd-free">
<option value="">Any</option>
<option value="yes">Has a free or trial hardware route</option>
<option value="paid">Paid only</option>
</select></label>
<label>Minimum qubits
<select name="qubits" id="qcd-qubits">
<option value="0">Any count</option>
<option value="20">20 or more</option>
<option value="50">50 or more</option>
<option value="100">100 or more</option>
</select></label>
<label>Sort
<select name="sort" id="qcd-sort">
<option value="name">Name</option>
<option value="qubits">Qubit count</option>
<option value="sample">Braket 1,000-shot sample</option>
</select></label>
</div>
<p class="qcd-filter-actions"><button type="reset" class="btn ghost" id="qcd-reset">Clear filters</button></p>
</fieldset>
</form>
<noscript><p class="note">Filters and the shortlist tools need JavaScript. The full table, notes and worked example are below either way.</p></noscript>
<p class="qcd-status" id="qcd-status" role="status">Showing {n} processors.</p>

<div class="qcd-table-wrap">
<table class="qcd-table" id="qcd-table">
<caption>Cloud-accessible quantum processors, verified {esc(data["verified_label"])}</caption>
<thead><tr>
<th scope="col">Shortlist</th>
<th scope="col">Processor</th>
<th scope="col">Modality</th>
<th scope="col">Qubits</th>
<th scope="col">Cloud</th>
<th scope="col">Access</th>
<th scope="col">Billing unit</th>
<th scope="col">Sample cost</th>
</tr></thead>
<tbody>
{"".join(rows)}
</tbody>
</table>
</div>

<section class="qcd-shortlist" id="shortlist">
<h2>Shortlist</h2>
<p>Tick processors to build a shortlist. With JavaScript on, the page address updates so you can share the selection. You can also copy the list or download it as CSV.</p>
<p id="qcd-shortlist-empty">No processors shortlisted yet.</p>
<ul id="qcd-shortlist-list"></ul>
<p class="qcd-short-actions">
<button type="button" class="btn" id="qcd-copy" hidden>Copy shortlist</button>
<button type="button" class="btn ghost" id="qcd-csv" hidden>Download CSV</button>
<button type="button" class="btn ghost" id="qcd-link" hidden>Copy share link</button>
</p>
<p class="meta" id="qcd-live" role="status"></p>
</section>

<section id="processor-notes">
<h2>Processor notes</h2>
<p>Each card repeats the row with the access notes, billing detail and sources used for that machine.</p>
{"".join(cards)}
</section>

<section id="omitted">
<h2>Left off this list</h2>
<p>These systems are omitted because the public pages checked on {esc(data["verified_label"])} did not show them as generally reachable cloud processors.</p>
<ul>{omitted}</ul>
</section>

<section class="src" id="sources">
<h2>Sources</h2>
<p class="meta">Every qubit count, access path and price on this page comes from these provider documents, opened on {esc(data["verified_label"])}. PhotonDispatch is not affiliated with the companies listed. Nothing here is purchasing advice.</p>
<ul>{source_lis}</ul>
</section>
</div>
<script type="application/json" id="qcd-data">{payload}</script>
"""
    extra = f'<script defer src="../assets/directory.js?v={asset_ver}"></script>'
    page(
        PAGE_PATH,
        "Quantum cloud directory: processors you can run today | PhotonDispatch",
        "Compare cloud-accessible quantum processors by modality, published qubits, IBM Quantum, AWS Braket and Azure Quantum access, billing units and sample circuit cost.",
        body,
        1,
        [ld, bld],
        extra_head=extra,
    )
    return PAGE_PATH, VERIFIED, n
