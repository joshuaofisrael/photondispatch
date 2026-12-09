"""Evergreen guides and expanded static pages for PhotonDispatch.

Imported by build.py. Wording is page-specific on purpose.
Facts below were checked against the linked primary pages on 9 December 2026
unless the sentence points at an existing PhotonDispatch story instead.
"""

UPDATED = "2026-12-09"

def fig(slug, alt, caption, prefix):
    cap = caption.rstrip(". ") + '. <a href="https://photondispatch.com/image-policy/">AI-generated image</a>'
    return (
        f'<figure class="inl"><img src="{prefix}img/{slug}-1200.webp" '
        f'srcset="{prefix}img/{slug}-600.webp 600w, {prefix}img/{slug}-1200.webp 1200w" '
        f'sizes="(max-width:760px) 100vw, 720px" width="1200" height="630" alt="{alt}" '
        f'loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
    )

_TD = 'style="border:1px solid #1f2b3a;padding:8px 10px;text-align:left;vertical-align:top"'
_TH = 'style="border:1px solid #1f2b3a;padding:8px 10px;text-align:left;vertical-align:top;background:#111823"'

def _table(headers, rows):
    head = "".join(f"<th {_TH}>{h}</th>" for h in headers)
    body = []
    for row in rows:
        body.append("<tr>" + "".join(f"<td {_TD}>{c}</td>" for c in row) + "</tr>")
    return (
        '<table style="width:100%;border-collapse:collapse;margin:1.2em 0;font-size:.95rem">'
        f"<thead><tr>{head}</tr></thead><tbody>{''.join(body)}</tbody></table>"
    )

def home_guides():
    return """<section class="sec" id="guides"><div class="w"><h2 class="sh">Background, not headlines</h2>
<div class="prose" style="max-width:740px;margin:0;padding:0">
<p>The cards below are dated news. These three pages are the notes we wanted in front of a reader before the next press release lands. They don't expire when a company changes its slide.</p>
<ul>
<li><a href="guides/what-is-a-qubit.html">What a qubit is</a>, including the arithmetic that turns amplitudes into probabilities, and why one measurement is not the state.</li>
<li><a href="guides/qubit-hardware-compared.html">How the hardware types differ</a>, written so a 4,400-qubit annealer and a 105-qubit superconducting chip are not forced into one ranking.</li>
<li><a href="guides/how-to-read-a-quantum-claim.html">How to read a quantum claim</a>, with a worked sum on a published 99.5 percent gate figure.</li>
</ul>
<p>Company and problem threads are on the <a href="topics/">topic pages</a>. The rules for what we will and won't print are on <a href="standards.html">editorial standards</a>.</p>
</div></div></section>"""

def category_intro(cat):
    p = "../"
    texts = {
        "hardware": f"""
{fig("iqm-halocene-upgrade-program-1000-qubits-sc26", "Gold-plated quantum computer cryostat hanging in a lab, no logos or readable text", "A cryostat illustration. Hardware stories on this desk name a machine. The picture does not", p)}
<p>This desk is for machines and the parts inside them: chips, traps, fridges, switches, the boxes that show up in a data centre. A qubit count with no error figure and no statement of what kind of qubit it is does not belong in a comparison, even if the headline is tempting. Superconducting circuits, trapped ions, neutral atoms, photons, silicon spins and quantum annealers fail in different ways. <a href="../guides/qubit-hardware-compared.html">The hardware guide</a> keeps them in separate rows.</p>
<p>Stories worth opening first if you are new to the page: <a href="../news/ibm-quantum-nighthawk-r3-520-qubits.html">IBM's Nighthawk r3 specification</a> (a build target of 520 qubits and 10,000 operations, in IBM's words), <a href="../news/quantinuum-helios-99-9995-logical-fidelity-color-code.html">Quantinuum's Helios logical-fidelity claim</a>, <a href="../news/diraq-silicon-spin-quantum-equinix.html">Diraq's eight-qubit silicon system in a Sydney data centre</a>, and <a href="../news/xanadu-hyperlight-7mdb-optical-switch.html">the Xanadu and HyperLight switch-loss figure</a>. The last of those is a components measurement. It is filed here because the object is hardware, not because it is a computer you can log into.</p>
<p>If the piece is really about a contract, a quarter, or an award, it may also appear under industry. The category is the desk. The <a href="../topics/">topic pages</a> are the thread.</p>
""",
        "algorithms": f"""
{fig("what-is-shors-algorithm", "Quantum processor chip held in tweezers under blue light", "Illustration of a chip in tweezers. Algorithm pages are about procedures, not this photograph", p)}
<p>Two very different things get called an algorithm story on a quantum site, and this desk holds both. One is a procedure a quantum computer might run: Shor's factoring method, a quantum kernel, a hybrid linear solver. The other is a classical cryptographic standard written so that a future quantum computer does not break it. NIST finished three of those standards on 13 August 2024. They are FIPS 203, 204 and 205. Mixing "a lab ran a circuit" with "a standards body published a document" is how roundups go wrong.</p>
<p>Start with the procedure if you want the threat model. <a href="../news/what-is-shors-algorithm.html">What Shor's algorithm does</a> separates period-finding from the folklore that a quantum laptop factors your bank tomorrow. Then the standards: <a href="../news/ml-kem-ml-dsa-slh-dsa-what-they-do.html">what ML-KEM, ML-DSA and SLH-DSA each do</a>, <a href="../news/why-pqc-matters-for-tls.html">why that shows up in TLS</a>, and <a href="../news/nist-ir-8547-public-key-2030-2035.html">the 2030 and 2035 transition dates</a> in NIST IR 8547. Resource estimates, such as the Alice &amp; Bob and Iceberg qubit counts for RSA-2048, are paper counts. They are labelled as estimates in the stories. They are not demonstrations.</p>
<p>The arithmetic for reading a fidelity number, which is what decides whether an algorithm fits on a given chip, is in <a href="../guides/how-to-read-a-quantum-claim.html">how to read a claim</a>.</p>
""",
        "industry": f"""
{fig("q-ctrl-290-million-series-c-salesforce-ventures", "Researcher seen from behind adjusting cables on a quantum cryostat, no logos", "Illustration of a person working on a cryostat, face not shown. Funding stories are about money and contracts, not this scene", p)}
<p>Industry, on this site, means money, contracts, installations and awards. It does not mean the physics worked. A Series A can close and the chip can still be mediocre. A revenue line can jump because of an acquisition. An award can celebrate a deployment that has not published a benchmark. We print the figures the company or the agency published, attribute them, and leave the performance claim in whatever story actually measured something.</p>
<p>The larger items in the grid have that split written into them. IonQ's quarter is a set of revenue and guidance numbers from the company. Q-CTRL's round is a financing the company described, including a valuation it stated. The CHIPS award to Atom Computing is a government agreement with a ceiling, not a 10,000-qubit machine switched on that week. D-Wave's Italy item is an award for a project to install an annealing system. If you need the rule we apply to all of them, it is on the <a href="../standards.html">standards page</a>, and the commercial relationship we don't have with these firms is on the <a href="../disclosure.html">advertising disclosure</a>.</p>
<p>None of this is a recommendation to buy or sell anything. The disclaimer on a funding story is there because the source is the company.</p>
""",
        "research": f"""
{fig("trapped-ion-simulation-aharonov-bohm-loop", "Optical table with lasers, mirrors and beam paths in a dark lab", "Illustration of an optical table. Research stories distinguish a paper from a press release", p)}
<p>Research, here, means a result someone measured or calculated, as opposed to a round they raised. The standard we want is a paper or a lab note a reader can open. A company blog can still be the right source when the company is the lab, and then the sentence says "the company says" until someone else has repeated the work. Google's Willow posts are an example: the blog is the primary account, and we don't promote it to an independent replication.</p>
<p>A few pieces reward reading before the rest of the grid. <a href="../news/quantum-error-correction-basics.html">Error-correction basics</a> and <a href="../news/what-is-a-logical-qubit.html">logical qubits</a> are the vocabulary. <a href="../news/google-magic-state-cultivation-willow-science.html">Magic-state cultivation on Willow</a> is a specific experiment with a number attached. <a href="../news/riken-symplectic-double-code-fewer-qubits-state-preparation.html">RIKEN's state-preparation paper</a> is explicit that the saving showed up in simulation. That last distinction is the one we most often have to add, because headlines don't.</p>
<p>If you want the method rather than another result, <a href="../guides/how-to-read-a-quantum-claim.html">how to read a claim</a> walks through a fidelity figure until the percentage stops sounding like a grade.</p>
""",
        "policy": f"""
{fig("nist-ir-8547-public-key-2030-2035", "Stainless equipment safe on a wheeled cart in a dark aisle of server racks", "Illustration of a locked cabinet in a server aisle. Policy stories are documents and budgets, not this safe", p)}
<p>Policy on PhotonDispatch means a public body did something you can point at: a standard, a budget line, a registration window. It is a thin desk by design. We don't write a story every time a minister says "quantum" at a conference. The three pieces below are the ones with a document.</p>
<p>NIST is the one with a date that network operators can put on a calendar. IR 8547, which we covered when it appeared, says quantum-vulnerable public-key algorithms are deprecated after 2030 and disallowed after 2035. That is a transition document for federal systems, not a prediction that a cryptographically relevant quantum computer arrives in 2030. The algorithms meant to replace the vulnerable ones are already standards: FIPS 203, 204 and 205, approved on 13 August 2024. Read <a href="../news/nist-ir-8547-public-key-2030-2035.html">the IR 8547 note</a> next to <a href="../news/ml-kem-ml-dsa-slh-dsa-what-they-do.html">what those three standards do</a> and <a href="../news/harvest-now-decrypt-later-explained.html">why traffic recorded now still matters</a>.</p>
<p>The UK package is a different object, a spending announcement. On 13 October 2026 the government described £78 million split as £50 million for sensing and positioning, £20 million for networking components, and £8 million for apprenticeships. Those three pots add up, which is a useful check, and they buy different things. Sensors are not a quantum computer. The apprenticeships are a training target, 150 people by 2030 in UKRI's account, not a cohort that has already graduated. Details and the government links are in <a href="../news/uk-78m-quantum-sensing-networking-quest-apprentices.html">the £78 million story</a>.</p>
<p>The FCA item is an experiment that has not started. The regulator said on 5 November 2026 that a Quantum Experimentation Group would launch in the first quarter of 2027, and that interested firms could register until 31 December 2026. The first problem it named is detection work on a synthetic dataset. That is a plan to look, not a finding that quantum methods beat the tools banks already run. <a href="../news/fca-quantum-experimentation-group-financial-crime.html">The story</a> stays inside what the FCA published.</p>
<p>Nothing on this desk is legal advice. A transition date in a NIST document is a fact about that document. What it requires of your own system is a question for your counsel and your standards team.</p>
""",
    }
    return texts[cat]

def about_html():
    p = ""
    return f"""
{fig("quantum-error-correction-basics", "Gold-plated stages of a dilution refrigerator with rows of coaxial cables", "The picture is a generic dilution refrigerator. PhotonDispatch covers the machines and the claims made about them. The photograph is not one of those machines", p)}
<h1>About PhotonDispatch</h1>
<p>PhotonDispatch is a news desk for people who have to read quantum announcements and would like the claim separated from the evidence before lunch. That includes engineers who have been handed a vendor slide, policy staff tracking NIST and research budgets, reporters at other outlets checking a number, and students who want the vocabulary without a course enrolment. It is not a trading site, not a lab, and not a place that will tell you what to buy.</p>
<p>The beat is quantum computing and the technologies pressed against it: the hardware (superconducting circuits, trapped ions, neutral atoms, photonics, silicon spins, annealers), the algorithms and the post-quantum standards written because of them, the funding and contracts, the papers, and the occasional government document that actually changes a deadline. We publish a short story when there is a primary source, and a longer guide when the same confusion keeps showing up in those stories. The guides live at <a href="guides/">guides</a>. The running threads live at <a href="topics/">topics</a>.</p>
<h2>Who it is for, and who it is not</h2>
<p>If you want a sentence you can repeat in a meeting, with the subject of the verb still attached, you are who we write for. "IBM says Nighthawk r3 will be built for 10,000 operations" is that kind of sentence. "Quantum just changed everything" is not, and you will not find it here.</p>
<p>If you want a price target, a legal opinion, or a clinical claim, this is the wrong desk. Funding stories carry a note that the figures come from the company and are not a recommendation. Health does not come up, and if a source strayed into it we would not launder it into advice. The <a href="disclaimer.html">disclaimer</a> is the formal version of this paragraph.</p>
<h2>How a story gets researched</h2>
<p>The order is dull on purpose. We open the primary document first: the company post, the agency release, the paper or the standards PDF. Then, if the primary document is thin or paywalled in a way that hides the result, we open one secondary account and say so. Numbers, dates and short quotations have to appear in a source we linked. If a figure is only in a search snippet, it does not go in the story. Company targets stay in the company's mouth. "The company says" and "the paper reports" are different tools, and we try not to drop one of them just because the sentence reads faster without it.</p>
<p>We do not reconstruct a result we have not seen. A resource estimate is labelled an estimate. A simulation is labelled a simulation. A selection into a test program is not rewritten as a speedup. Where we have a view about what the evidence does not show, it goes under an Analysis label or it stays out. The worked rules, with the awkward cases, are on the <a href="standards.html">editorial standards</a> page.</p>
<h2>How often pages change</h2>
<p>News stories show a published date and a last-updated date. The updated date moves when we change the copy, not when we merely look at it. A wrong number is corrected in the article once we have checked the fix against a source, and a significant correction is also listed on the <a href="corrections.html">corrections</a> page. Typos that don't touch a fact may be fixed without a log line. If you are the person who spotted the error, the corrections page says what to include so we can find the sentence.</p>
<p>Guides are not on the news clock. We revise a guide when a standard or a definition it relies on changes, or when a reader shows us that a passage is unclear or wrong. The date under the title is the date of that revision. A guide that cites NIST will not silently grow a new FIPS number. We would rather leave a gap than fill it from memory.</p>
<h2>What the byline means</h2>
<p>Stories carry the byline PhotonDispatch Staff. That is this desk. It is not a guest expert, and it is not a personal biography. We don't publish staff credentials, and we don't attach a person's name to the copy. Correspondence goes through the <a href="contact.html">contact form</a> or the public issue tracker linked there. Please don't put private information in a public issue.</p>
<h2>Pictures</h2>
<p>The images are illustrations, generated for the page, and the caption says so. They are not photographs of the lab, the chip, or the people in the story. A golden fridge on an IBM story is a generic fridge. The rule, and what to do if a caption is missing, is the <a href="image-policy/">image policy</a>.</p>
<h2>Independence</h2>
<p>Companies do not pay for coverage, and coverage is not for sale. We don't run affiliate links. If that ever changes, the <a href="disclosure.html">disclosure</a> page changes first, in public, and the story itself gets a label. Ownership and the terms you accept by using the site are in the <a href="terms.html">terms</a>. How the site handles the contact form, analytics and advertising cookies is in the <a href="privacy.html">privacy policy</a>, which is the place those details belong.</p>
<p>If you only read one more page after this, make it <a href="guides/how-to-read-a-quantum-claim.html">how to read a claim</a>. It is the method the news stories are trying to follow, written out with the arithmetic visible.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def standards_html():
    p = ""
    return f"""
{fig("what-is-shors-algorithm", "Quantum processor chip held in tweezers under blue light", "Illustration only. A picture on a standards page is not evidence for a story", p)}
<h1>Editorial standards</h1>
<p>These are the rules the desk actually uses. They are stricter than "be accurate," because accuracy without a subject ("who says this?") is how a press release gets reprinted with our name on it.</p>
<h2>What we open before we write</h2>
<p>Every factual claim has to trace to a named source a reader can open: a company announcement, a regulator or government release, a filing, a paper, or a news outlet we have read rather than skimmed from a snippet. The links sit at the bottom of the story. We prefer the primary document. A secondary outlet is for context or for when the primary post is incomplete, and we say which sentences come from which.</p>
<p>If we cannot verify a number, a date or a quotation, we leave it out. We do not estimate a missing figure and then round it. We do not invent a quotation to make a paragraph move. One short quotation, attributed, is enough. The rest is our wording.</p>
<h2>Attribution, with the cases that cause arguments</h2>
<p>"IBM says the processor will be built for 520 qubits" is allowed when IBM's post says that. "The processor has 520 qubits" is not, unless a source we cite has counted them in a machine that exists. A roadmap year is a plan. We write "the company targets" or "the company plans." We do not write the year as if the machine had already been delivered.</p>
<p>A paper's result stays inside the conditions of the paper. A simulation is a simulation. A resource estimate is an estimate. A selection into a government test program is a selection. None of those become "quantum advantage" by being placed in a headline. If a company uses a phrase like "quantum utility," we quote or paraphrase it as the company's phrase.</p>
<p>We describe something as independently checked only when the source of the check is in the story. "Confirmed" is a high bar. Most of our industry copy does not clear it, and should not pretend to.</p>
<h2>Fairness</h2>
<p>We do not state or imply wrongdoing by a named person or company unless an authoritative source reports it, and then we attribute that source. We do not speculate about why an executive said something, and we do not diagnose companies. Criticism that belongs in the piece is about the evidence: what was measured, what was omitted, what a reader should not infer. That criticism stays labelled when it is our judgment rather than a fact from a document.</p>
<h2>Analysis</h2>
<p>Opinion sits under an Analysis heading, apart from the reported paragraphs. If a sentence is not in a source and is not in that labelled block, it does not ship. When we are unsure which side of the line a sentence is on, we cut it. The archive is more useful with a hole than with a guess.</p>
<h2>Corrections and updates</h2>
<p>Each story shows when it was published and when it was last updated. A factual error is fixed in the article after we have checked the correction against a source, and the updated date changes. Significant corrections are also logged on the <a href="corrections.html">corrections page</a>, with the date and what changed. A significant correction, for us, means a reader could have repeated a wrong number, a wrong date, a wrong attribution, or a wrong description of what was actually shown. A typo that does not do that may be fixed without a log line.</p>
<p>Guides are revised when the underlying standard or definition changes, or when the copy is wrong or misleading. The date on the guide is the revision date. We do not backdate.</p>
<h2>Images</h2>
<p>Illustrations are generated for the page, captioned, and linked to the <a href="image-policy/">image policy</a>. They are not evidence. They do not depict a real identifiable person or the real event. If a caption is missing, that is an error and it goes through the corrections route like a bad number.</p>
<h2>What we will not publish</h2>
<p>Unsourced performance rankings. Headlines that turn a company's target into a completed result. Copy that tells a reader to buy or sell a security, or that presents legal, medical or tax instruction as if we were their advisor. Anything we cannot trace. Paid placement dressed as a story. The commercial line, including the fact that coverage is not for sale, is on the <a href="disclosure.html">disclosure page</a>.</p>
<h2>How to challenge a story</h2>
<p>Use the <a href="contact.html">contact form</a>. Include the URL, the sentence, and a source for the fix. We would rather get a blunt note with a link than a general complaint that "the tone was off." Tone complaints still get read. A wrong number gets fixed faster if you show the document.</p>
<p>Independence: PhotonDispatch is not affiliated with the companies it covers unless a story says so, and none of the current stories say so. Ownership details are in the <a href="terms.html">terms</a>.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def contact_html(form, contact):
    p = ""
    return f"""
{fig("why-pqc-matters-for-tls", "Dense colorful fiber jumpers in carrier racks along an empty aisle", "Fibre racks, illustrated. Messages to the desk do not travel on this network. They go through the form below", p)}
<h1>Contact</h1>
<p>Write to the desk if a story has a wrong fact, if you hold the rights to something we should not have used, or if you have a document we should read. The form below is the route that reaches a person. It asks for a name, an email and a message. That is all we want.</p>
<p>For a correction, the message that gets fixed fastest includes three things: the URL of the page, the sentence you are challenging, and a link to a source that supports the change. "Your IBM piece is wrong" leaves us hunting. "The second paragraph says 520 qubits were delivered. IBM's post says the chip will be built for 520. Here is the post" can be checked the same day. The policy behind that, including what we log in public, is on the <a href="corrections.html">corrections page</a>.</p>
<p>For a copyright notice, use the same form and follow the list on the <a href="copyright.html">copyright page</a>, which tracks the elements a proper notice needs. Don't put passwords, account numbers, or other people's private information in the message. We don't need them, and the form is email, not a vault.</p>
<p>We read what arrives. We don't promise a clock time for a reply, because we won't invent a service level we don't run. If the note is a correction with a source, fixing the page matters more than writing back. If we need to ask you something, we will use the email address you typed.</p>
<p>Two things this form is not. It is not a way to get investment, legal, medical or tax advice. It is not a brokerage for introductions to labs or companies. Questions about how the site handles the address you type are answered in the <a href="privacy.html">privacy policy</a>, not by a special deal on this page.</p>
{form}
<h2>A public route, if you would rather not use the form</h2>
{contact}
<p>The issue tracker is public. Use it for corrections you are willing to have on the open web. Include the article link, the sentence, and a source. Do not post personal data there. Security reports about the site itself can use the same tracker. Please describe the behaviour, not a working exploit against a third party.</p>
<p>Editorial arguments about what we should cover next are welcome, and they compete with the documents already open on the desk. A tip that points at a primary source will get further than a tip that points at a rumour. The rules for what we do with a document once we have it are the <a href="standards.html">editorial standards</a>.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def corrections_html(contact, clog):
    p = ""
    return f"""
{fig("nist-ir-8547-public-key-2030-2035", "Stainless equipment safe on a wheeled cart in a dark aisle of server racks", "Illustration of a locked cabinet. Corrections are logged in public, not stored in this picture", p)}
<h1>Corrections</h1>
<p>We get facts wrong sometimes. When we do, the fix goes into the article, the article's last-updated date moves, and a correction that could have misled a reader is written down on this page. Quietly editing a number and hoping nobody notices is not the policy.</p>
<h2>What we change in place</h2>
<p>A wrong number, a wrong date, a misattributed quotation, or a sentence that describes a simulation as if it were a device: those are corrected in the story as soon as we have checked the replacement against a source. The new sentence should be something a reader can verify from the sources at the bottom, not a softer version of the same mistake.</p>
<p>If a claim cannot be tied to a cited source at all, we cut it or we narrow it until it can. We don't leave an unsourced figure in place because it has been up for a week and search engines have indexed it.</p>
<p>A typo that does not change a fact, a name, a date or an attribution may be fixed without a line in the log. "Significant" means a careful reader could have repeated the error. Spelling "millikelvin" wrong is annoying. Reporting the wrong fidelity is significant.</p>
<h2>What the log is for</h2>
<p>The log is the public record of significant fixes: the date, the story, and what changed. It is not a comment section, and it is not an apology tour. If the log is empty, that means we have not yet posted a significant correction, not that every sentence on the site is beyond challenge. The stories themselves still carry updated dates when the copy moves.</p>
<p>A concrete test, using a mistake we have not made on purpose. Writing that a 520-qubit processor "is online" when the source says it "will be built" is significant, because a reader could repeat the stronger claim. Writing "millikelvin" as "milikelvin" is a typo. The first gets a log line. The second can be fixed in place. If you are unsure which you have found, send it anyway.</p>
<h2>How to send a correction</h2>
{contact}
<p>Include the URL, the sentence, and a source for the version you think is right. If you are writing about your own company, say so. A company pointing at its own later blog post is a useful tip, and it is still a company source. We will attribute it that way after we have opened the post. Please don't send account numbers, health information, or other people's private material. The <a href="contact.html">contact page</a> explains the form. The <a href="standards.html">standards page</a> explains what we require of a source before we will treat it as decisive.</p>
<h2>Requests to amend a description of a named party</h2>
<p>If you are a named person or you represent a named company and you want a passage amended, use the same route. Identify the passage and the source you want us to check. We will look. We don't remove a documented, attributed fact because it is inconvenient. We do remove or rewrite a passage that the sources don't support.</p>
<h2>Corrections log</h2>
{clog}
<p><em>Policy last updated: 9 December 2026.</em></p>
"""

def terms_html(name, L, llc):
    p = ""
    return f"""
{fig("ml-kem-ml-dsa-slh-dsa-what-they-do", "Gold chip package, a clear glass block and a coil of yellow wire on a black perforated table", "Still life used as an illustration on the terms page. It is not a depiction of a contract or of any company", p)}
<h1>Terms of use</h1>
<p>These terms govern your use of {name}, owned and operated by {L}. By using the site you agree to them. If you do not agree, don't use the site. The rest of this page says what that means in practice, without adding bargains that are not in the short legal text.</p>
<h2>What you can do with the copy</h2>
<p>The articles, the guides and the illustrations are ours unless a caption says otherwise. You may link to any page. You may quote a brief passage, which in practice means a sentence or two, with attribution and a link back to the page you took it from. Republishing a full article, a full guide, or an image needs written permission. "Brief" is not "most of the piece with a link at the bottom." If you are unsure, ask through the <a href="contact.html">contact form</a> before you repost.</p>
<p>Company names, product names and logos mentioned in stories belong to their owners. We use them so a reader can tell which firm a document came from. That mention is not a sponsorship, a partnership, or a licence for anyone else to use those marks.</p>
<h2>What the site is not promising</h2>
<p>The site is provided "as is," without warranties of any kind. We work to the <a href="standards.html">editorial standards</a>, and we correct errors as the <a href="corrections.html">corrections policy</a> describes. That process is not a warranty that a page is complete, current, or fit for a particular decision. Quantum claims move. A story is about the sources it cites on the date it cites them.</p>
<p>To the fullest extent permitted by law, {llc} is not liable for damages arising from your use of the site. This is a publication. It is not your advisor. Decisions about security systems, procurement, or securities are yours, or your counsel's, or your investment adviser's.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of the State of Florida, USA. Disputes are resolved in the state or federal courts located in Florida. We are not offering a special venue by email, and a message through the contact form does not change these terms.</p>
<h2>Changes</h2>
<p>We may update these terms. The date below changes when we do. Continued use of the site after a change means you accept the updated terms. Material changes belong on this page in readable prose, not buried in a file nobody linked.</p>
<p>Feeds and automated reuse sit under the same rule. Linking a headline plus a sentence, with credit, is the use these terms expect. Copying a guide into a newsletter, or training a product on the full text and serving that text back, is not a brief quotation. If that is the project, write first through the <a href="contact.html">contact form</a>.</p>
<p>Related pages, because readers land here looking for them: <a href="privacy.html">privacy</a>, <a href="copyright.html">copyright and notices</a>, <a href="disclaimer.html">disclaimer</a>, <a href="disclosure.html">advertising disclosure</a>.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def privacy_html(name, L, analytics):
    p = ""
    return f"""
{fig("harvest-now-decrypt-later-explained", "Shelves of black storage cartridges in a dim archive room with a brass padlock on one cartridge", "Illustration of archived cartridges. We do not store reader accounts. The picture is not our infrastructure", p)}
<h1>Privacy policy</h1>
<p><em>Last updated: 9 December 2026.</em></p>
<p>This policy explains how {L}, operator of {name}, handles information. It describes the site as it is built. We don't run user accounts, we don't run a newsletter signup, and we don't ask you to create a profile to read a story.</p>
<h2>What we collect</h2>
<p>{analytics}Our hosting provider (GitHub Pages) may log standard technical data (such as IP address and browser type) for security and operations. If you contact us through the contact form, your name, email address and message are sent by email to the site owner via the FormSubmit.co form service, and we keep them only to respond.</p>
<p>That contact-form list is the personal information we deliberately receive. Don't send us other people's private information, account numbers, or health details. We don't need them to correct a story. If you include them anyway, we will delete what we don't need once the message has been handled, and we would rather you had left them out.</p>
<h2>Cookies and analytics</h2>
<p>With your consent, we use <strong>Google Analytics 4</strong> (a service of Google LLC) to understand how readers use the site. It collects information such as pages viewed, time on page, referring site, approximate location (country/city, derived from IP address), device, browser and operating system. Google Analytics 4 does not log or store full IP addresses. It sets first-party cookies named <code>_ga</code> and <code>_ga_&lt;container-id&gt;</code>, which last up to 2 years, to distinguish visitors and sessions.</p>
<p><strong>Consent and opt-out:</strong> Google Analytics is not loaded and sets no cookies unless you click "Accept" in our cookie banner (we use Google Consent Mode with analytics storage denied by default). Your choice is stored in your browser's local storage. You can change it at any time via the "Cookie settings" link in the site footer. Declining removes Google Analytics cookies set by this site. You can also install the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out browser add-on</a>. For how Google uses this data, see <a href="https://policies.google.com/privacy" rel="noopener">Google's Privacy Policy</a> and <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses information from sites that use its services</a>.</p>
<p>Declining analytics is a separate choice from ad personalization. One lives in our banner. The other lives in Google's own ads settings, linked in the next section. Doing one does not automatically do the other.</p>
<h2>Advertising</h2>
<p>We may show advertisements through <strong>Google AdSense</strong>, a service of Google LLC. Google and other third-party vendors may use cookies to serve and measure those ads, including ads based on your visits to this site and other sites. You can opt out of personalized advertising at <a href="https://adssettings.google.com" rel="noopener">https://adssettings.google.com</a>. Whether ads are on the site today is a separate statement from this permission. The <a href="disclosure.html">advertising disclosure</a> says what the commercial relationship currently is, and it is the page we update if that changes.</p>
<h2>Sharing</h2>
<p>We do not sell personal information. The contact message goes to the site owner via FormSubmit so we can answer it. Analytics, if you have accepted it, is processed by Google as described above. Hosting logs are the host's. We don't pass your email to the companies we write about.</p>
<h2>Your rights</h2>
<p>You may request access to or deletion of information you sent us through the <a href="contact.html">contact page</a>. Say which email address you used and what you want deleted or copied. We will handle requests about the messages we actually hold. We cannot delete a copy that Google or the host holds under their own policies. Those requests go to them.</p>
<p>The site is not directed at children, and we don't knowingly collect personal information from children. If you believe a child has sent us a message, tell us through the contact form and we will delete it.</p>
<h2>Governing law</h2>
<p>This policy is governed by the laws of the State of Florida, USA.</p>
"""

def disclaimer_html(name, L):
    p = ""
    return f"""
{fig("iceberg-quantum-pinnacle-1-2-rsa-2048-estimate", "Dark data centre aisle of servers with blue lights and a translucent padlock reflected in glass", "Illustration of a data-centre aisle. The disclaimer is about what the words on this site are for, not this photograph", p)}
<h1>Disclaimer</h1>
<p>Content on {name} is for general information. It is not investment advice, legal advice, tax advice, medical advice, or any other professional advice. You are responsible for the decisions you make after reading it, including the decision to go and read the source we linked.</p>
<h2>What a news sentence is</h2>
<p>A story that says a company reported a revenue figure is a report of that announcement. It is not a view on whether the shares are cheap or expensive. A story that says a company targets a qubit count in 2030 is a report of a target. It is not a forecast by us that the target will be met, and it is not a forecast that it will be missed. We don't add the missing half.</p>
<p>A guide that explains a fidelity calculation is teaching you how to read a percentage. It is not a measurement of your vendor's machine, and it is not an instruction to buy or reject a system. The worked example in <a href="guides/how-to-read-a-quantum-claim.html">how to read a claim</a> says this in the arithmetic itself. The same limit applies there.</p>
<h2>Sources and completeness</h2>
<p>We check facts against the sources listed on the page. We still miss things, sources still get revised, and a page can be incomplete without being careless. We accept no liability for loss or damage arising from reliance on the content, to the fullest extent permitted by law. If you need a fact for a filing, a contract, or a safety decision, go to the primary document and to the professional whose job that decision is.</p>
<h2>Images and names</h2>
<p>Images are illustrations. They are not photographs of the events, products, or people in the stories. The <a href="image-policy/">image policy</a> is the longer version. Company and product names are trademarks of their owners, used so you can identify the source. {name} is not affiliated with those companies unless a page says so.</p>
<p>Two sentences, so the boundary is visible. "IonQ said its quarterly revenue was $173.8 million" is a report of a company figure, and it belongs in a story if the release says it. A sentence that tells a reader to purchase a security because of that quarter is advice, and it does not belong anywhere on this site. The same split applies to a standards date. We can report that NIST's transition document talks about 2030 and 2035. We cannot tell you that your own system is compliant. That judgment is not a news sentence.</p>
<p>If a paragraph here would change a filing, a clinical decision, or a portfolio, it is the wrong paragraph to lean on. Close it, open the source we linked, and talk to the person whose job that decision is. Worked sums on the guides are arithmetic from a cited percentage. They are not a fresh measurement of anyone's machine.</p>
<p>{name} is owned and operated by {L}. This disclaimer is governed by the laws of the State of Florida, USA. The terms that go with it are on the <a href="terms.html">terms page</a>.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def copyright_html(name, L):
    p = ""
    return f"""
{fig("what-is-fn-dsa-fips-206", "Small matte black hardware module with a glowing cyan circular seal on a steel bench", "Illustration of a small hardware module. It is not a rights registry and not a photograph of a notice", p)}
<h1>Copyright and DMCA policy</h1>
<p>All original articles, guides, text and AI-generated images on {name} are owned by {L} unless a caption or a credit says otherwise. You may link to our pages and quote brief excerpts with attribution and a link back. Republishing full articles, full guides, or images requires written permission, which you can ask for through the <a href="contact.html">contact form</a>.</p>
<h2>What "brief" means</h2>
<p>A sentence or two, enough to make a point, with the link next to it. Copying the guide and adding a credit line is not brief. Copying the illustration into a slide deck is not brief. If your use is for a classroom and you are unsure, ask. We would rather answer than discover a full reprint later.</p>
<h2>Reporting infringement</h2>
<p>If you believe material on {name} infringes your copyright, send a notice through the <a href="contact.html">contact form</a> that includes:</p>
<ol>
<li>Your physical or electronic signature.</li>
<li>Identification of the copyrighted work.</li>
<li>The URL of the material you claim is infringing.</li>
<li>Your contact information.</li>
<li>A statement that you have a good-faith belief the use is not authorized by the copyright owner, its agent, or the law.</li>
<li>A statement, under penalty of perjury, that the information is accurate and that you are the owner or authorized to act on the owner's behalf.</li>
</ol>
<p>Those six items are what a notice needs in order to be something we can act on, rather than a general complaint. We will review valid notices and remove or disable access to infringing material where that is the right response. A notice that doesn't identify the URL leaves us guessing, and we will ask you for it.</p>
<p>What happens next, in ordinary language: we match your description to the URL, we look at whether the page is using the work, and if the notice holds we take the material down or replace it. We do not publish a stopwatch for that review. A complete notice moves faster than a note that says "you used our photo somewhere." If you are the person whose material was removed and you think that was wrong, the counter-notice path below is the route. Arguing the point only in a public issue, without the statutory details, does not substitute for it.</p>
<h2>Counter-notice</h2>
<p>If your material was removed and you believe that was a mistake, you may send a counter-notice through the same form with the details required by 17 U.S.C. § 512(g). We follow that process. We don't negotiate a private exception to it over a vague email.</p>
<h2>Trademarks</h2>
<p>Company and product names on the site are trademarks of their owners and are used for identification. Mention on PhotonDispatch is not a licence to reuse those marks, and it is not a statement that the owner endorses the story.</p>
<h2>Governing law</h2>
<p>This policy is governed by the laws of the State of Florida, USA.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def disclosure_html(name, L):
    p = ""
    return f"""
{fig("gartner-quantum-market-shapers-ionq-d-wave", "Gold-plated tiers and copper cables of an unbranded quantum computer cryostat", "Illustration of a cryostat. No company paid for this page or for the stories it describes", p)}
<h1>Advertising and affiliate disclosure</h1>
<p>{name} is owned and operated by {L}. We currently do not display advertising and do not participate in affiliate programs. No company pays us to cover it, and coverage is never for sale. A funding story about a firm is not a commercial relationship with that firm. A link to a company's own blog is a source link, not a paid placement.</p>
<p>If you are reading a page and looking for the sponsorship label, and you don't see one, that is because there isn't a sponsor. We would rather run a short disclosure that says "none" than a vague line about "partners" that means nothing.</p>
<p>Source links are not ads. They sit in the body, where we point at a document, and again in the sources list at the bottom of a story. They go to the company, the journal, or the agency that the sentence relies on. They do not pay us, and they do not carry a sponsor badge, because a badge on a source link would imply a deal that does not exist. If you ever see a module that is not a story, not a guide, and not that sources list, and it is not labelled, that is a bug in this disclosure. Tell us on the <a href="contact.html">contact form</a> and name the URL.</p>
<p>We also don't take free hardware, travel, or a conference slot in exchange for a story. A company that wants coverage should send the document. The document is the whole offer. Access to a lab, if it ever happened, would be described in the story, not quietly swapped for a kinder verb.</p>
<h2>If that changes</h2>
<p>If we add advertising, sponsored content, or affiliate links later, they will be labelled on the page where they appear, this page will be updated in the same breath, and editorial decisions stay independent of the commercial relationship. Where we were paid, including a commission if you bought something through a link, we would say so next to the link. That is the standard in the U.S. Federal Trade Commission's <a href="https://www.ftc.gov/legal-library/browse/rules/endorsement-guides" rel="noopener">Endorsement Guides</a>. We are not currently in that situation. The sentence above is the rule we would follow, not a description of a program we run.</p>
<p>Advertising cookies, if ads are served, are described in the <a href="privacy.html">privacy policy</a>, including the link to Google's ads settings. The privacy page is allowed to say we may show ads through Google AdSense, because that is the permission and the vendor. This page is where we say whether we are actually doing it. Today, we are not.</p>
<h2>What independence looks like in a story</h2>
<p>Company figures stay attributed to the company. We don't trade a softer headline for access, and we don't accept draft approval from the firms we cover. Tips are welcome through the <a href="contact.html">contact form</a>. A tip is not a commission. The writing rules are the <a href="standards.html">editorial standards</a>.</p>
<h2>Governing law</h2>
<p>This disclosure is governed by the laws of the State of Florida, USA.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def image_policy_html():
    return f"""
{fig("xanadu-hyperlight-7mdb-optical-switch", "Photonic chip with glowing red waveguides and fibres, no logos or readable text", "This is the sort of illustration the policy is about: a generic chip, captioned, not a photo of the device in the story", "../")}
<h1>Image policy</h1>
<p>Most images on PhotonDispatch are generated illustrations. They do not show the real event, the real laboratory, or real people as they appeared. A cryostat on an IBM story is not IBM's cryostat. A laser table on an Oxford story is not the Oxford table. The caption is part of the sentence, and the caption says so.</p>
<p>Each generated illustration is labelled <a href="/image-policy/">AI-generated image</a>, and that label links to this page. If you are looking at a figure and the caption is missing, treat that as a defect and tell us through the <a href="../contact.html">contact form</a>. A picture without a caption is not allowed to imply it is evidence.</p>
<h2>What the pictures are allowed to be</h2>
<p>Generic and photoreal: a fridge, a wafer, a fibre aisle, a chip in tweezers, an optical table. No real person's face, no real company's logo rendered as if we had photographed their product, no scene staged to look like a specific press conference or a specific accident. The alt text describes what is in the frame. It is not a second headline smuggling in a claim the story doesn't make.</p>
<p>We use these pictures because a page of unbroken text is hard to read, and because we will not scrape a company's press photo and pretend it is ours. The tradeoff is honest only if the caption stays. Decorative does not mean documentary.</p>
<h2>Photographs that are not generated</h2>
<p>Some articles may use a Creative Commons photograph or another licensed photo. If that happens, the credit under the image names the photographer, the licence, and a link to the original. You can tell the two species apart from the caption. "AI-generated image" means we made the picture and it is not a record of the event. A photographer's name and a licence means it is a photograph under that licence. The rights record for the generated pictures is that the site owner holds the rights, as stated in the image credits produced with the build.</p>
<h2>What to do if an image is misleading</h2>
<p>Send the URL, describe what the picture implies, and say what a reader could wrongly conclude. If the caption is present and accurate, we may still change the picture when the scene is too easy to misread as the real device. If the caption is missing or claims the picture is a photo of the event, that is a correction, and it follows the <a href="../corrections.html">corrections policy</a>.</p>
<p>The writing rules for the text around the picture are the <a href="../standards.html">editorial standards</a>. An illustration does not relax them.</p>
<p>On the page, the practice is simple enough to check without opening the stylesheet. The words "AI-generated image" are a link, and the link brings you here. The alt text describes the frame (a fridge, a wafer, a fibre aisle) and does not add a claim the story does not make. The homepage hero is the same kind of illustration, captioned the same way. A picture is never the proof of the paragraph next to it. If you need proof, use the sources list. The picture is there so the page is not a wall of type.</p>
<p><em>Last updated: 9 December 2026.</em></p>
"""

def guides_index_html():
    p = "../"
    return f"""
{fig("what-is-a-logical-qubit", "Close-up of a generic qubit chip with a grid of pads, wire-bonded to a gold carrier", "A generic chip, illustrated. The guides explain the words. The news pages apply them to a dated source", p)}
<h1>Guides</h1>
<p class="meta">Last updated <time datetime="{UPDATED}">9 December 2026</time></p>
<p>These pages stay up when the news moves on. They exist because the same three confusions show up in otherwise unrelated announcements: what a measurement actually returns, why two "qubit counts" are often counts of different objects, and how to tell a target from a result.</p>
<p><a href="what-is-a-qubit.html">What a qubit is</a> does the state vector slowly, with a 75/25 worked example taken from the way IBM teaches the same arithmetic, plus the no-cloning point that stops several bad analogies. Read it before you try to interpret a fidelity.</p>
<p><a href="qubit-hardware-compared.html">How the hardware types differ</a> puts superconducting circuits, trapped ions, neutral atoms, photons, silicon spins and annealers in separate rows. The numbers in that table are either attributed to a document or left out. A ranking that needs a number we don't have is not in the table.</p>
<p><a href="how-to-read-a-quantum-claim.html">How to read a claim</a> is the desk method in long form. The worked sum uses a 99.5 percent two-qubit figure a company actually published, and then it says what that sum is not. If you only have time for one of the three, make it that one, then come back for the definitions you still need.</p>
<p>News that uses this vocabulary is filed under <a href="../category/hardware.html">hardware</a>, <a href="../category/algorithms.html">algorithms</a>, <a href="../category/research.html">research</a>, <a href="../category/industry.html">industry</a> and <a href="../category/policy.html">policy</a>. Threads that follow one firm or one problem are on the <a href="../topics/">topic pages</a>. The rules for updating these guides are on <a href="../standards.html">editorial standards</a> and, in shorter form, on <a href="../about.html">about</a>.</p>
<p>A guide is revised when a cited standard changes or when the copy is wrong. It is not revised just to look fresh. The date under each title is the date we last changed it.</p>
<p>Which one to open depends on the sentence someone just forwarded you. A percentage, especially a fidelity, belongs with the claim guide, because the verb and the kind of qubit change what the percentage means. Two vendor slides that both lead with a qubit count belong with the hardware guide, because the count is often of different objects. An argument in a meeting that "the qubit is zero and one at the same time" belongs with the qubit page, which replaces that sentence with the squares of two amplitudes. Reading all three in order is fine. It is not required, and they are not chapters of one essay.</p>
<p>What these pages will not do: name a winning company, move when a blog post drops, or stand in for the sources list on a news story. If a figure in a guide and a figure in a story look like they clash, check the date and the subject of the verb. The story is about one document. The guide is about the definition that document is using. The <a href="../corrections.html">corrections page</a> is how you tell us a definition here has gone stale.</p>
<p>The date under each title is a revision date, not a promise that the cited PDF is frozen. A guide checked in December 2026 can be overtaken by a standards update the next week. News moves faster than these pages. Use a story for the week's document and a guide for the words that document is using.</p>
"""

def guide_qubit():
    p = "../"
    return f"""
{fig("what-is-a-logical-qubit", "Close-up of a generic qubit chip with a grid of pads, wire-bonded to a gold carrier", "A generic packaged chip. A qubit is a physical system with two levels, not this picture of a package", p)}
<p>A bit is a switch that is either 0 or 1. A qubit is a physical system with two levels that you can prepare, rotate, and then measure. The measurement hands you one ordinary bit. Everything people call strange sits in the description you use before that measurement, and in the fact that you don't get to keep the description and the bit at the same time.</p>
<p>You don't need a course to follow a news story. You do need to stop treating "the qubit was both" as a result. It isn't a result. It's a sloppy summary of a state, and the state has arithmetic.</p>
<h2>Write the state down</h2>
<p>One qubit is written α|0⟩ + β|1⟩. Alpha and beta are complex numbers, the amplitudes, and the squares of their absolute values add up to 1. Those squares are the probabilities of the two measurement outcomes. IBM's learning notes walk through the equal case carefully: (1/√2)|0⟩ + (1/√2)|1⟩. Square each coefficient and you get 1/2 and 1/2. Measure, and you see 0 or 1 about half the time. You never see a dial that reads "one over root two."</p>
<p>The same notes give a state that is not a fair coin: (√3/2)|0⟩ − (i/2)|1⟩. Square the absolute values. (√3/2)² is 3/4. (1/2)² is 1/4. So this state comes back 0 about 75 percent of the time and 1 about 25 percent of the time. The factor of i is a phase. It does not change those two probabilities. It matters later, when a second gate makes this amplitude cancel or reinforce another one. If you throw the phase away and keep only the 75 and the 25, you have an ordinary weighted coin. Algorithms that depend on cancellation have nothing left to work with.</p>
<p>A common mistake is to drop the square roots and write (1/2)|0⟩ + (1/2)|1⟩, as if the coefficients were already probabilities. Square those and you get 1/4 + 1/4, which is not 1. That expression is not a state. Another mistake is to add the amplitudes instead of the squares and announce a probability of √3/2. That number is about 0.866, and it is not the chance of seeing 0.</p>
<p>IBM's own text says the slogan "both at once" misleads, because a measurement returns 0 or 1 and you do not observe the superposition as an outcome. The state is the mathematical object that tells you the probabilities, and that lets amplitudes interfere. Whether you think the superposition is "really there" before you look is a philosophical argument the news story does not need. The probabilities are the part you can check.</p>
<h2>One shot is one bit</h2>
<p>Measurement returns a single outcome and leaves the qubit in that outcome. The previous state is gone. IBM's introductory circuit lesson calls the repeated runs "shots." If you need to know that a preparation was the 75/25 state rather than the 50/50 state, you run the same circuit many times and look at the histogram. A single 0 is compatible with both. It is also compatible with a broken control line that always returns 0. Shot count is part of the result. A paper that hides it is asking you to trust a picture of one bit.</p>
<p>Gates, unlike measurement, are reversible in the ideal description. You can rotate a state and rotate it back. Measurement is the step that is not like that. When a press release says a machine "read out the qubits," it is talking about this irreversible step, after which you hold classical bits and a log file. The quantum state is not sitting in the log waiting to be copied.</p>
<h2>You cannot photocopy an unknown state</h2>
<p>William Wootters and Wojciech Zurek showed in 1982 that there is no operation that copies an arbitrary unknown quantum state perfectly. The Nature paper is the citation people mean by the no-cloning theorem. The practical consequence is blunt. You cannot measure a spare. You cannot keep a backup qubit that is guaranteed to match a qubit whose state you don't already know. Error correction, which is a different and real thing, does not violate this. It spreads the information so that a damaged piece can be inferred from parity checks, without cloning the unknown state into a drawer. The mechanism is in <a href="../news/quantum-error-correction-basics.html">the error-correction explainer</a>, and the thing you are protecting is a <a href="../news/what-is-a-logical-qubit.html">logical qubit</a>.</p>
<p>Loss follows from the same fact. If a photon is absorbed, that qubit is gone. There isn't a silent duplicate. That is why a components result about optical loss, such as the switch figure in our <a href="../news/xanadu-hyperlight-7mdb-optical-switch.html">Xanadu and HyperLight story</a>, is more informative than a slogan about "harnessing light."</p>
<h2>Entanglement is a correlation you check afterwards</h2>
<p>Two qubits can be prepared so that the bits you eventually read are linked more tightly than two independent coins. IBM's first-circuit lesson builds that link with a Hadamard on one qubit and a CNOT onto the second, and then says that measuring one tells you what you will get from the other. Read the next sentence too. You do not choose which bit appears. You learn it when you look, and the other party learns the matching bit when they look. Comparing notes shows you the correlation. It does not give either of you a way to pick the message. If a pitch says entanglement sends information instantly, ask which bit the sender got to choose. If the answer is "none, it's random," you are hearing a description of correlation, not of a radio.</p>
<h2>What this page does not decide</h2>
<p>None of the arithmetic says that a particular chip works. A qubit in a headline might be a superconducting circuit, an ion, a neutral atom, a photon, or a spin in silicon. Those are different machines with different failure modes, separated in <a href="qubit-hardware-compared.html">the hardware comparison</a>. A percentage in a headline might be a physical gate fidelity or a logical one. The way to tell, including a sum that shows why 99.5 percent is not "almost perfect" for a long circuit, is in <a href="how-to-read-a-quantum-claim.html">how to read a claim</a>.</p>
<h2>Questions that actually come up</h2>
<h3>Does the qubit hold both values until I look?</h3>
<p>It holds a state with two amplitudes. A measurement returns one bit, with probabilities given by the squares of those amplitudes. IBM's teaching notes warn that "both at once" is the version that causes the confusion, and they are right to warn.</p>
<h3>Why do the photos look like chandeliers?</h3>
<p>Superconducting chips sit in dilution refrigerators. IBM's account of its characterization lab says the fridge there holds chips at 15 millikelvin. An ion trap is an optical table and a vacuum chamber, not that chandelier. The photo on any one of our stories is a labelled illustration, not the device named in the headline. See the <a href="../image-policy/">image policy</a>.</p>
<h3>Can I ignore phases if I only care about the probabilities?</h3>
<p>You can, right up until a second gate turns the phase into a change in those probabilities. That conversion is the whole trick. A news story that quotes only the final histogram is quoting the probabilities after the interference, not instead of it.</p>
<h3>Where does Shor's algorithm fit?</h3>
<p>Shor's method uses this machinery, interference over a superposition, to find the period of a function, which is the step that makes factoring efficient on a large enough quantum computer. It is not a thing a 100-qubit noisy chip does to a 2048-bit key on a Tuesday. The bounded version is <a href="../news/what-is-shors-algorithm.html">our Shor explainer</a>, and the standards written because of that future machine start at <a href="../news/ml-kem-ml-dsa-slh-dsa-what-they-do.html">ML-KEM, ML-DSA and SLH-DSA</a>.</p>
<div class="src"><h2>Sources</h2>
<ul>
<li><a href="https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/quantum-mechanics-basics" rel="noopener">IBM Quantum Learning: quantum mechanics basics, including measurement and the warning about "both at once" (checked 9 December 2026)</a></li>
<li><a href="https://quantum.cloud.ibm.com/learning/en/courses/utility-scale-quantum-computing/bits-gates-and-circuits" rel="noopener">IBM Quantum Learning: bits, gates and circuits, including the 75 percent example (checked 9 December 2026)</a></li>
<li><a href="https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program" rel="noopener">IBM Quantum Learning: shots, Hadamard and CNOT (checked 9 December 2026)</a></li>
<li><a href="https://doi.org/10.1038/299802a0" rel="noopener">Wootters and Zurek, Nature 299, pages 802 to 803 (1982), a single quantum cannot be cloned</a></li>
<li><a href="https://research.ibm.com/blog/ibm-quantum-characterization-lab-tour" rel="noopener">IBM Research, 18 December 2024: the characterization-lab fridge holds chips at 15 millikelvin</a></li>
</ul>
</div>
<p>Related on this site: <a href="../topics/error-correction.html">error-correction stories</a>, <a href="../category/algorithms.html">the algorithms desk</a>, <a href="../about.html">how this desk researches a page</a>.</p>
"""

def guide_hardware():
    p = "../"
    rows = [
        ["Superconducting circuits", "An electrical circuit on a chip, controlled with microwaves", "A dilution refrigerator. IBM says the characterization-lab fridge holds chips at 15 millikelvin", "Google's Willow post describes a 105-qubit superconducting chip. IBM's Nighthawk r3 post is a 520-qubit build target", "Treating the fridge photo as proof the chip exists"],
        ["Trapped ions", "Internal states of a charged atom, held by electric fields, driven by lasers", "A vacuum chamber and an optical table, not a chandelier", "Quantinuum described a 56-qubit H2 at RIKEN. Cornell and Oxford published small-ion experiments, not products", "Assuming IonQ and Quantinuum are one machine because both say ion"],
        ["Neutral atoms", "Uncharged atoms held and addressed with light", "Laser hardware and vacuum, details vary by group", "Our Atom Computing story is a CHIPS award aimed at large future systems, not a switched-on machine of that size", "Reading the award ceiling as a current qubit count"],
        ["Photons", "Properties of light, such as path or polarisation, often in a waveguide", "Loss. A missing photon is a missing qubit", "Xanadu and HyperLight stated a 7 millidecibel switch loss. PsiQuantum's item here is a partnership, not a loss number", "Filing a quarterly revenue report as a photonics breakthrough"],
        ["Silicon spins", "The spin of an electron in a lithographed semiconductor device", "Chip-fab processes. Burkard and coauthors review why that is the point of the approach", "Diraq said an eight-qubit silicon system was running in an Equinix data centre in Sydney, drawing under 20 kW", "Hearing 'semiconductor' and assuming the error rates match a transistor"],
        ["Quantum annealing", "A different model: the machine searches for a low-energy configuration", "Also superconducting and cold, in D-Wave's systems, but the program is not a gate circuit", "D-Wave's Advantage2 datasheet says 4,400+ qubits and 20-way connectivity. Those are annealing qubits", "Ranking 4,400 against Willow's 105 as if they were the same object"],
    ]
    return f"""
{fig("diraq-silicon-spin-quantum-equinix", "Macro of blue silicon wafers standing in a black cassette boat", "Wafers in a cassette, illustrated. Silicon-spin efforts talk like a fab. This is not Diraq's wafer", p)}
<p>Qubit counts from different labs are not one leaderboard. A superconducting circuit, a trapped ion, a neutral atom, a photon, a silicon spin and an annealing qubit are different bets about what should carry the information. Some of them are not even running the same kind of program. If a chart sorts them by a single integer, the chart has already given up.</p>
<p>The table is a reading aid. Every count in it is either tied to a document we link or it is not in the table. Empty cells would have been more honest than a borrowed number, so missing comparisons are missing on purpose.</p>
{_table(["What you are holding", "The qubit", "What the engineering bill looks like", "A figure you can actually cite", "The mistake we keep seeing"], rows)}
<h2>Superconducting circuits</h2>
<p>These are electrical circuits, printed on a chip, that behave as quantum systems when they are cold enough and quiet enough. Control is microwave pulses. The package lives in a dilution refrigerator. IBM's write-up of its characterization lab says that fridge holds the chips at 15 millikelvin, which is the concrete temperature we are willing to repeat, because IBM stated it about that lab. It is not a universal law about every superconducting group on earth.</p>
<p>Google's Willow announcement, which we re-read for <a href="../topics/google-quantum-ai.html">the Willow hub</a>, describes a 105-qubit processor and a set of error-correction claims. Read those claims there, in Google's wording, not as a badge. IBM's Nighthawk r3 note is a specification the company said it will build: 10,000 operations, 520 qubits. <a href="../news/ibm-quantum-nighthawk-r3-520-qubits.html">The story</a> keeps the future tense. Wiring, calibration and the sheer number of cables are the tax this approach pays for fast gates on a chip. Error correction is not optional color. It is the response to that tax, explained in <a href="../news/quantum-error-correction-basics.html">the basics piece</a>.</p>
<h2>Trapped ions</h2>
<p>Here the qubit is an internal state of an atom that has had an electron removed, so it responds to electric fields. Lasers do the gates. The pictures look like optical tables because they are optical tables. <a href="../news/cornell-chip-laser-cooling-trapped-ion-150-microseconds.html">Cornell's result</a> is about cooling one calcium ion faster using light from a chip. <a href="../news/trapped-ion-simulation-aharonov-bohm-loop.html">Oxford's</a> used two strontium ions as a tiny physics experiment. Quantinuum's separate claim, that a 56-qubit H2 is what got installed at RIKEN, is a company statement about a system, filed under <a href="../news/quantinuum-riken-reimei-h2-upgrade.html">that headline</a>. Same family of qubit. Not the same kind of sentence.</p>
<p>IonQ is the other firm whose name pulls a lot of our ion coverage, and much of that coverage is revenue, a deal, or a sensor pitch. Those pages are listed on <a href="../topics/ionq.html">the IonQ hub</a>. Don't average them with Oxford's two ions and call it "the state of trapped ions."</p>
<h2>Neutral atoms, photons, spins</h2>
<p>Neutral atoms are uncharged, so the trap is light rather than a radio-frequency electrode. The story we have is not a physics paper. It is a Commerce Department award to Atom Computing, with a ceiling the agency stated, aimed at machines that would control very large arrays. The ceiling is funding. It is not a qubit count you can put in the table today. <a href="../news/atom-computing-100-million-chips-rd-award-finalized.html">Read it as an award.</a></p>
<p>Photons encode information in light. The failure you should remember is loss, and the reason a lost photon hurts is that you cannot clone a replacement. The components number on this site is Xanadu and HyperLight's stated drop in switch insertion loss to 7 millidecibels. PsiQuantum's number, in the same month, doesn't exist: the AMD item discloses a partnership and a planned investment of unstated size. QCi's number is revenue. Three different objects. The <a href="../topics/photonic.html">photonics hub</a> separates them because the cards alone will not.</p>
<p>Silicon spins use the spin of an electron in a device made by the same broad industrial methods as other chips. Guido Burkard, Thaddeus Ladd, Andrew Pan, John Nichol and Jason Petta review that program in Reviews of Modern Physics (2023). Their abstract makes the sales pitch in scientific form: a spin is a natural two-level system, and the devices are lithographically fabricated, so the existing microelectronics industry is part of the plan. That is the idea. It is not a fidelity. The concrete deployment sentence we have is Diraq's: an eight-qubit silicon spin system the company said was live in Equinix Sydney, drawing under 20 kilowatts, with a company target of 256 qubits within a year. Targets in a year's time are targets. <a href="../news/diraq-silicon-spin-quantum-equinix.html">The story keeps them that way.</a></p>
<h2>Annealing is a different column</h2>
<p>D-Wave's own product pages describe quantum annealing as a search for a low-energy configuration, used for optimization problems, and they describe gate-model computing as a separate effort aimed at circuits. The Advantage2 datasheet says the annealing system has 4,400+ qubits, 20-way connectivity and 44,000+ couplers. Quote those as D-Wave's specifications for an annealer. Do not drop them into a bar chart beside Willow's 105 and declare a winner. The Italy award we covered is an award for a project to deploy one of these annealing systems. It added no new fidelity table. <a href="../news/d-wave-digital-innovation-award-italy-advantage2.html">That is the whole story.</a></p>
<h2>A test you can apply in a meeting</h2>
<p>Before you accept a ranking, write down four fields: the physical system, the count, the error metric they actually published, and whether the program is a gate circuit or an anneal. If the error metric is missing, you have a headcount. Headcounts are not useless. They are just not a result. The habit, with a numerical example, is <a href="how-to-read-a-quantum-claim.html">how to read a claim</a>. The two-level system all of these rows are trying to build is <a href="what-is-a-qubit.html">the qubit page</a>.</p>
<h2>Questions people bring to this comparison</h2>
<h3>Can I ignore annealing if I only care about "real" quantum computers?</h3>
<p>You can decide it is a different product. You shouldn't pretend its qubit count answers a question about gate-model machines, in either direction. D-Wave will tell you annealing is the product that runs optimization jobs today. Gate-model labs will tell you annealing doesn't run their circuits. Both descriptions can be true.</p>
<h3>Does "photonic" mean the computer runs at room temperature?</h3>
<p>Don't assume it. Detectors and other parts of a photonic stack are often cold even when the chip with the waveguides is not. If the press release doesn't say which part is cold, the press release didn't tell you.</p>
<h3>Why is neutral atoms almost empty on this site?</h3>
<p>Because we don't write a hardware explainer from a funding announcement and then fill the gaps. When we have a measured result, it will go on the <a href="../category/research.html">research desk</a> with the paper linked. Until then the honest cell is the award, not a guessed fidelity.</p>
<div class="src"><h2>Sources</h2>
<ul>
<li><a href="https://research.ibm.com/blog/ibm-quantum-characterization-lab-tour" rel="noopener">IBM Research, 18 December 2024: characterization-lab fridge at 15 millikelvin</a></li>
<li><a href="https://blog.google/technology/research/google-willow-quantum-chip/" rel="noopener">Google, Hartmut Neven, Meet Willow (9 December 2024; discussed on our Willow hub)</a></li>
<li><a href="https://doi.org/10.1103/RevModPhys.95.025003" rel="noopener">Burkard, Ladd, Pan, Nichol and Petta, Reviews of Modern Physics 95, 025003 (2023), semiconductor spin qubits</a></li>
<li><a href="https://www.dwavequantum.com/solutions-and-products/product-overview/" rel="noopener">D-Wave product overview: annealing and gate-model described as different jobs (checked 9 December 2026)</a></li>
<li><a href="https://www.dwavequantum.com/media/3ikjqkyw/d-wave-advantage2-data-sheet-final.pdf" rel="noopener">D-Wave Advantage2 datasheet: 4,400+ qubits, 20-way connectivity (checked 9 December 2026)</a></li>
<li><a href="../news/quantinuum-riken-reimei-h2-upgrade.html">PhotonDispatch on the Reimei H2 upgrade, with that story's sources</a></li>
<li><a href="../news/xanadu-hyperlight-7mdb-optical-switch.html">PhotonDispatch on the 7 millidecibel switch claim, with that story's sources</a></li>
<li><a href="../news/diraq-silicon-spin-quantum-equinix.html">PhotonDispatch on Diraq's Sydney system, with that story's sources</a></li>
</ul>
</div>
<p>More context: <a href="../topics/ibm.html">IBM stories</a>, <a href="../topics/trapped-ions.html">trapped-ion stories</a>, <a href="../category/hardware.html">the hardware desk</a>.</p>
"""

def guide_claims():
    p = "../"
    return f"""
{fig("rigetti-q3-2026-cepheus-108q-99-5-percent-fidelity", "Gold-plated dilution refrigerator cryostat open in a physics lab, no logos", "Illustration of an open cryostat. The worked example below uses a published fidelity figure, not this picture", p)}
<p>The useful question is rarely "is quantum real." It is: what was measured, by whom, on which kind of qubit, and what did the document not show. Most misleading sentences in this beat are grammatically fine. They just use a verb that means "plans" in a sentence shaped like "did."</p>
<h2>Read the verb before the number</h2>
<p>"Reached," "reports," "targets," "estimates," and "was selected" are different claims. A selection into a test-user program, which is what the Jij and Mitsubishi Electric item actually is, means a proposal was accepted onto a platform that is still being built. It does not mean a thermal-fluid solver got faster. A resource estimate, which is what the Alice &amp; Bob and Iceberg RSA-2048 pieces are, means someone counted resources on paper under stated assumptions. It does not mean a machine factored a 2048-bit key. A quarter's revenue means money the company says it recognized. It does not mean a gate error moved.</p>
<p>If you do only one thing with a new story on this site, circle the verb and then check that our sentence uses the same one. That is also the standard on the <a href="../standards.html">standards page</a>.</p>
<h2>Don't mix physical and logical</h2>
<p>A physical qubit is the device: the circuit, the ion, the atom. A logical qubit is one unit of information spread across many physical qubits so that errors can be caught. The definitions are in <a href="../news/what-is-a-logical-qubit.html">what a logical qubit is</a> and <a href="../news/quantum-error-correction-basics.html">how error correction uses syndromes</a>. Quantinuum's Helios figure is a logical fidelity the company reported. A two-qubit gate fidelity on a superconducting chip is a different measurement. Putting them in one sorted column produces a ranking that no experimentalist would sign.</p>
<p>The same split applies to "below threshold." The phrase means the error rate fell as the code got bigger, which is the behaviour a code needs if it is ever going to help. Google used it about Willow. It is not a synonym for "good computer." Our <a href="../topics/google-quantum-ai.html">Willow hub</a> keeps Google's wording next to the blog post.</p>
<h2>A worked sum, so 99.5 percent has a scale</h2>
<p>Rigetti said its Cepheus-1-108Q system met a 99.5 percent median two-qubit fidelity. Take that exactly as a company figure, reported in <a href="../news/rigetti-q3-2026-cepheus-108q-99-5-percent-fidelity.html">our note</a>, not as a number we remeasured. Fidelity 0.995 means the miss rate on that reported median is 0.005, half a percent per such gate.</p>
<p>Now a toy model, and only a toy model. Pretend each two-qubit gate succeeds or fails independently, and pretend you need 1,000 of them to all succeed. The chance is 0.995 multiplied by itself 1,000 times. That product is about 0.00665, which is about 0.67 percent. Under this cartoon, a circuit of that length fails on almost every shot. The chip has not published this circuit, correlated errors are real, readout errors are extra, and a compiler may use a different gate count. The sum is not a Rigetti benchmark. It is a way to see why a fidelity that sounds like an A grade is still hungry for error correction once the circuit is long.</p>
<p>The same cartoon at higher fidelities, so you can feel the slope: 0.999 to the power 1,000 is about 0.37. And 0.9999 to the power 1,000 is about 0.90. Half a percent, a tenth of a percent, and a hundredth of a percent are not neighbours once you stack a thousand gates. If your application needs thousands of two-qubit gates and the honest median is 99.5 percent, you are in the regime the error-correction pages describe. You are not in the regime where raw physical qubits finish the job while everyone watches.</p>
<p>Watch the word in front of the percentage. Median is not the best pair on the chip, and it is not the worst. A median of 99.5 percent can sit next to a tail of qubits a compiler still has to use. Mean, median, and "our best pair" are three different press-release habits. Rigetti's sentence said median. If the next announcement drops that word, ask for it back before you reuse the cartoon above. The cartoon also assumes independent errors. Real noise clumps. Clumping can make the toy product look either too gloomy or too cheerful. It does not rescue a long circuit from a half-percent miss rate.</p>
<h2>Years on slides</h2>
<p>IBM saying Nighthawk r3 will be built for 10,000 operations on 520 qubits is a build specification in an announcement. Write it in the future tense and link <a href="../news/ibm-quantum-nighthawk-r3-520-qubits.html">the story</a>. Alice &amp; Bob doubling a 2030 logical-qubit target is the company editing its own plan. The plan can be sincere and still not be a result. We don't add a probability that the date will slip. We also don't add a probability that it will hold. Both would be fiction.</p>
<h2>Money is a different page</h2>
<p>A round, a government award and a quarterly filing tell you about an organization. They are often newsworthy. They don't contain a T1 time. Our funding stories say the figures are the company's or the agency's, and the <a href="../disclaimer.html">disclaimer</a> says that is not a recommendation. The <a href="../disclosure.html">disclosure</a> says nobody paid us to run the story. If you want the physics, click through to a research piece. If the only piece is the round, then the physics was not in the document.</p>
<h2>How to use the sources at the bottom</h2>
<p>Each news story ends with the documents the facts came from. Open the primary one if the number matters to you. If a figure in our sentence is not in those documents, that is a correction, and the <a href="../corrections.html">corrections page</a> tells you what to send. We would rather fix a sentence than defend it. Guides move more slowly than news. This one was checked against the documents linked below on 9 December 2026. If NIST publishes a revised transition document after that, this page is stale until the date under the title moves. Say so if you notice. Don't assume we noticed.</p>
<h2>Questions worth asking of the next announcement</h2>
<h3>Is a preprint a result?</h3>
<p>It is a result the authors are willing to show you before a journal has finished with it. Cite it as a preprint, keep the authors as the subject of the sentence, and don't upgrade it to "peer-reviewed" because a blog sounded confident. Some of our stories are about preprints. They say so.</p>
<h3>Two companies both say 99.9 percent. Are they tied?</h3>
<p>Not unless you know it is the same metric. Median two-qubit gate fidelity, a readout fidelity, a logical fidelity on a distance-3 code, and a fidelity after readout-error mitigation are four numbers. Ask which one, on how many qubits, with how many shots, and whether the mitigation was applied before the percentage was printed.</p>
<h3>Should I treat a roadmap year as a deadline?</h3>
<p>Treat it as the company's deadline for itself. Your migration off old public-key cryptography has a different calendar, and it is written down by NIST, not by a startup. IR 8547's 2030 and 2035 language is covered in <a href="../news/nist-ir-8547-public-key-2030-2035.html">that story</a>. It does not move because a lab slipped a processor.</p>
<div class="src"><h2>Sources</h2>
<ul>
<li><a href="../news/rigetti-q3-2026-cepheus-108q-99-5-percent-fidelity.html">PhotonDispatch: Rigetti's stated 99.5 percent median two-qubit fidelity, with the company source linked from that page</a></li>
<li><a href="https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards" rel="noopener">NIST, 13 August 2024: FIPS 203, 204 and 205 finalized</a></li>
<li><a href="../news/what-is-a-logical-qubit.html">PhotonDispatch: what a logical qubit is</a></li>
<li><a href="../standards.html">PhotonDispatch editorial standards</a></li>
</ul>
</div>
<p>Use it on a live page: <a href="../category/research.html">research</a>, <a href="../category/industry.html">industry</a>, <a href="../topics/error-correction.html">error correction</a>, <a href="what-is-a-qubit.html">the qubit arithmetic</a>, <a href="qubit-hardware-compared.html">the hardware rows</a>.</p>
"""

def guides():
    return [
        {
            "slug": "what-is-a-qubit",
            "title": "What a qubit is | PhotonDispatch",
            "h1": "What a qubit is",
            "desc": "Measurement returns one bit. The amplitudes set the odds. A worked 75/25 example, no-cloning, and the mistakes that warp quantum news.",
            "html": guide_qubit(),
        },
        {
            "slug": "qubit-hardware-compared",
            "title": "How quantum hardware types differ | PhotonDispatch",
            "h1": "How the main quantum hardware types differ",
            "desc": "Superconducting circuits, ions, atoms, photons, silicon spins and annealers are different bets. Counts are cited or left out.",
            "html": guide_hardware(),
        },
        {
            "slug": "how-to-read-a-quantum-claim",
            "title": "How to read a quantum computing claim | PhotonDispatch",
            "h1": "How to read a quantum computing claim",
            "desc": "Circle the verb, separate logical from physical, and run the arithmetic on a published 99.5 percent fidelity before you trust it.",
            "html": guide_claims(),
        },
    ]
