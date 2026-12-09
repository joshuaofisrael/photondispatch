"""Unique hub copy. Each page has its own wording. build.py and topic_hubs.py import this."""

def fig(slug, alt, caption):
    cap = caption.rstrip(". ") + '. <a href="https://photondispatch.com/image-policy/">AI-generated image</a>'
    return (
        f'<figure class="inl"><img src="../img/{slug}-1200.webp" '
        f'srcset="../img/{slug}-600.webp 600w, ../img/{slug}-1200.webp 1200w" '
        f'sizes="(max-width:760px) 100vw, 720px" width="1200" height="630" alt="{alt}" '
        f'loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>'
    )

def ibm():
    return fig(
        "ibm-quantum-nighthawk-r3-520-qubits",
        "Technician seen from behind at a wafer microscope in a cleanroom, no logos or faces",
        "Illustration of a cleanroom inspection bench. It is not IBM's lab and not a Nighthawk chip",
    ) + """
<p>IBM's quantum stories on this site are about superconducting processors you program with circuits, and about the classical machines sat next to them. The qubit count is never the whole sentence. IBM's Nighthawk r3 announcement, which we reported on 11 November 2026, says the processor will be built to run 10,000 operations across 520 qubits, with a plan to link two processors in 2027. That is a build target in a company post, not a paper showing those operations already ran.</p>
<p>The Chicago item is different in kind. IBM said a System Two was unveiled at Hyde Park Labs on 6 November 2026, and that it would later move to the Illinois Quantum and Microelectronics Park. A machine on a loading dock is not the same fact as a fidelity table. Read <a href="../news/ibm-quantum-system-two-chicago-hyde-park.html">the Chicago story</a> for who said what at the unveiling, and <a href="../news/ibm-quantum-nighthawk-r3-520-qubits.html">the Nighthawk note</a> for the 520-qubit specification.</p>
<p>Two other IBM threads here are about the classical side of error correction. Pelagos is an open-source tool IBM and AMD released for testing decoders on GPUs. The Oak Ridge and Fermilab items are co-design plans that put IBM hardware next to supercomputers. If the words "logical qubit" and "decoder" are still fuzzy, start with <a href="../news/what-is-a-logical-qubit.html">what a logical qubit is</a> and then <a href="../news/quantum-error-correction-basics.html">the error-correction explainer</a>. A bank's claim that it hit "quantum utility" on IBM hardware is the bank's claim. It sits in the grid below, and it is not an IBM benchmark.</p>
<p>For a wider comparison of the hardware IBM is building against ions, atoms, photons and spins, use <a href="../guides/qubit-hardware-compared.html">the hardware comparison</a>. For a method you can apply to the next IBM slide, use <a href="../guides/how-to-read-a-quantum-claim.html">how to read a claim</a>.</p>
"""

def ionq():
    return fig(
        "ionq-quantum-navigation-gps-denied-optical-clocks-30-days-gravimeters",
        "Ship deck at sea with a yellow chute and crew seen from behind, no faces or logos",
        "Illustration of a ship deck. It is not an IonQ trial and not a photograph of a named vessel",
    ) + """
<p>IonQ builds trapped-ion quantum computers, and a lot of what the company publishes is the business around that hardware. This page mixes both, so it helps to sort the sentences before you compare IonQ with anyone else.</p>
<p>The revenue figures are the company's accounts. Our <a href="../news/ionq-q3-2026-record-revenue-guidance.html">Q3 2026 note</a> reports what IonQ said it booked, including the guidance range it then set. That is a financial fact about a public company, checked against the company's own release, and it says nothing about gate error. The Elisity acquisition is a deal, an all-stock purchase the company said it had closed. Deals change what the firm sells. They don't recalibrate a trap.</p>
<p>The navigation piece is a product pitch. IonQ described optical clocks and atomic sensors as a backup when GPS is jammed, and it gave figures for how long it says the clocks hold timing. Those numbers are IonQ's. Treat them as a specification the company is offering, and look for a third-party trial before you treat them as a fielded system. The QuantumCT item is easier to pin down: a stated number of cloud hours for users in Connecticut, which is access, not a scientific result.</p>
<p>DARPA's stage list is a government program status. Our <a href="../news/ionq-demasi-barrons-darpa-stage-c.html">note on the Barron's comments</a> keeps the program fact separate from later remarks by the company. Stage C is not a product review.</p>
<p>Ions, as a type of qubit, are explained with the other hardware families in <a href="../guides/qubit-hardware-compared.html">the comparison guide</a>. The trapped-ion stories that are not IonQ, including Quantinuum and the Oxford experiment, are gathered on <a href="trapped-ions.html">the trapped-ion hub</a>.</p>
"""

def quantinuum():
    return fig(
        "quantinuum-helios-99-9995-logical-fidelity-color-code",
        "Stainless steel vacuum chamber on an optical table with blue and violet laser beams",
        "Illustration of a vacuum chamber and lasers. It is not Quantinuum's Helios system",
    ) + """
<p>Quantinuum's machines are trapped-ion systems, the same broad family as IonQ, with a different architecture and a different set of public claims. Don't merge the two companies because both headlines say "ion".</p>
<p>The number readers trip on is the Helios figure. Quantinuum said Helios reached 99.9995 percent logical fidelity with a color code. "Logical" is doing the work in that sentence. It is not a raw two-qubit gate fidelity, and it is not a cross-vendor league table. The definition sits in <a href="../news/what-is-a-logical-qubit.html">what a logical qubit is</a>. The company's wording and the limits of what we could check are in <a href="../news/quantinuum-helios-99-9995-logical-fidelity-color-code.html">the Helios story</a>.</p>
<p>The Reimei upgrade is a deployment claim of another kind. Quantinuum and RIKEN said Japan's machine at Wako had been moved to a 56-qubit H2 system. That is a statement about which system is installed, not a new error-rate paper. The Nexus piece is a roadmap for a software platform, including a machine the company plans for 2029. A plan is a plan. The Abu Dhabi maritime item is a research partnership. The announcement did not claim an operational advantage at sea.</p>
<p>If you are holding a Quantinuum slide next to a superconducting qubit count, stop and read <a href="../guides/how-to-read-a-quantum-claim.html">how to read a claim</a> before you rank them. The hardware families are separated in <a href="../guides/qubit-hardware-compared.html">the comparison guide</a>.</p>
"""

def error_correction():
    return fig(
        "quantum-error-correction-basics",
        "Gold-plated stages of a dilution refrigerator with rows of coaxial cables",
        "Illustration of a dilution refrigerator. Error correction is a method, not this photograph",
    ) + """
<p>These stories share a problem, not a company. Physical qubits fail often enough that a long circuit dies unless you encode one reliable qubit across many noisy ones, measure the damage without destroying the data, and fix it. That encoding is a logical qubit. If you want the mechanism before the news, read <a href="../news/quantum-error-correction-basics.html">syndromes, thresholds and overhead</a> first. It is the page that explains why "below threshold" is a specific claim and not a compliment.</p>
<p>Then the results diverge, and the divergence is the point of this hub. Google's magic-state work and the Willow contextuality experiment are superconducting-chip papers. Quantinuum's Helios number is a trapped-ion logical fidelity the company reported. RIKEN's symplectic-double-code paper is a simulation of a cheaper state preparation, not a device that ran it. Pelagos is software for testing decoders on GPUs. Quantum Machines' result is a latency measurement for a decoder running against pre-sampled syndromes, which is a plumbing test, not a logical qubit you can rent.</p>
<p>A useful habit: write down whether the sentence is about a code on hardware, a code in simulation, a decoder's speed, or a vendor roadmap. Those four are not interchangeable. Alice &amp; Bob's cat-qubit estimates are resource counts on paper. They belong in the grid because the subject is error correction, and they are not a factoring demonstration.</p>
<p>The plain-language version of the overhead problem, including a worked gate-error sum, is in <a href="../guides/how-to-read-a-quantum-claim.html">how to read a claim</a>.</p>
"""

def trapped_ions():
    return fig(
        "trapped-ion-simulation-aharonov-bohm-loop",
        "Optical table with lasers, mirrors and beam paths in a dark lab",
        "Illustration of a laser table. Trapped-ion labs are full of optics. This is not the Oxford experiment",
    ) + """
<p>A trapped-ion qubit is an internal state of a charged atom, held by electric fields in a vacuum and driven with lasers. That is a different object from a superconducting circuit on a chip. The photos look like optical tables because the control is light, not a microwave line into a fridge. Two stories show the texture. <a href="../news/cornell-chip-laser-cooling-trapped-ion-150-microseconds.html">Cornell's cooling result</a> is about getting a calcium ion near its motional ground state faster, using light delivered through a chip. <a href="../news/trapped-ion-simulation-aharonov-bohm-loop.html">Oxford's two-ion experiment</a> used strontium ions to simulate a small lattice gauge theory. Neither is a product launch.</p>
<p>The company stories on this hub are IonQ and Quantinuum, plus Universal Quantum's integrated trap for two German Aerospace Center systems. They share the ion, not the balance sheet. IonQ's quarter is a revenue report. Quantinuum's Helios figure is a logical-fidelity claim. Universal Quantum described a large trap surface, on-chip control electronics and a link it says can move ions between modules. Each of those sentences has a different standard of evidence, which is why they are separate articles.</p>
<p>This hub also matches some stories because the company name matches, even when the week's news is a contract rather than a trap. Use <a href="ionq.html">the IonQ page</a> and <a href="quantinuum.html">the Quantinuum page</a> when you want one firm. Use <a href="../guides/qubit-hardware-compared.html">the hardware guide</a> when you want ions set next to circuits, atoms, photons and spins without a ranking that pretends they are one number.</p>
"""

def photonic():
    return fig(
        "xanadu-hyperlight-7mdb-optical-switch",
        "Photonic chip with glowing red waveguides and fibres, no logos or readable text",
        "Illustration of a chip with waveguides. It is not Xanadu's or HyperLight's device",
    ) + """
<p>Photonic approaches try to compute with light. The qubit might be a photon's path, its polarisation, or a more complicated state of the field in a waveguide. The failure mode to keep in your head is loss. A photon that is absorbed or scattered is gone. You cannot clone a spare, because an unknown quantum state cannot be copied. That is an old theorem, not a startup slogan. Wootters and Zurek published it in Nature in 1982. So a components company that cuts loss is working on the actual bottleneck, and a company that announces a partnership is doing something else. This page has both. Don't blend them.</p>
<p>The components number we have is specific. Xanadu and HyperLight said on 10 November 2026 that a thin-film lithium niobate process had brought optical-switch insertion loss to 7 millidecibels, from a 20 millidecibel mark they cited for 2025. Millidecibels are a loss unit. Seven of them is a very small loss per switch, which matters if a machine needs many switches and each one eats photons. The figure is the companies' measurement claim. We have not repeated the lab. The write-up is <a href="../news/xanadu-hyperlight-7mdb-optical-switch.html">here</a>.</p>
<p>PsiQuantum's item in the same month is a business agreement. AMD and PsiQuantum said they would co-design infrastructure for a large photonic machine, and AMD said it planned an equity investment. The size of that investment was not disclosed. There is no new photon-loss number in that story. Read it as a partnership, on <a href="../news/psiquantum-amd-expanded-partnership-equity-investment.html">this page</a>, and stop there.</p>
<p>Quantum Computing Inc.'s third-quarter note is a third kind of sentence. The company reported revenue, said acquisitions in photonics and packaging drove it, and reported a loss. Revenue is real information about a firm. It is not a boson-sampling record and it is not a loss figure for a switch. If a roundup lists these three as "photonic progress," it is stuffing a parts measurement, a partnership and a quarterly filing into one bar.</p>
<p>Where photons sit next to the other hardware bets, including what not to compare, is <a href="../guides/qubit-hardware-compared.html">the hardware guide</a>. The copying theorem comes up again, with the arithmetic, in <a href="../guides/what-is-a-qubit.html">what a qubit is</a>.</p>
"""

def topics_index():
    return fig(
        "what-is-a-logical-qubit",
        "Close-up of a generic qubit chip with a grid of pads, wire-bonded to a gold carrier",
        "Illustration of a generic chip carrier. Topic pages collect stories. They are not lab notebooks",
    ) + """
<p>A topic page follows one company, or one technical problem, across every story we have published. A category page is the desk the story was filed to on the day: hardware, algorithms, industry, research or policy. The same IBM announcement can be hardware and also sit on the IBM topic. Use topics when you want the thread. Use categories when you want the week's mix.</p>
<p>The company pages are not profiles and not investment cases. <a href="ibm.html">IBM</a> collects superconducting processors, the Chicago system and the decoder work around them. <a href="ionq.html">IonQ</a> mixes trapped-ion hardware with revenue, an acquisition and a navigation pitch, and the page says which sentence is which. <a href="quantinuum.html">Quantinuum</a> is the other ion-trap company we follow, with a logical-fidelity claim that should not be dropped into a column of raw gate errors. <a href="google-quantum-ai.html">Google Quantum AI</a> is the long one: Willow's published error-correction claims, checked against Google's blog, plus where a DARPA program list placed the group on a date we named.</p>
<p>The technology pages cut across firms. <a href="error-correction.html">Error correction</a> is the shared problem of making one reliable qubit out of many noisy ones. <a href="trapped-ions.html">Trapped ions</a> gathers the ion experiments and the ion companies, including stories that matched because the company name matched. <a href="photonic.html">Photonics</a> is shorter, and the three items on it are deliberately unlike each other: a switch-loss measurement, a partnership, and a quarterly revenue report. Read the intro before the cards or the cards will look like one trend.</p>
<p>Background that is not news lives in the guides. <a href="../guides/what-is-a-qubit.html">What a qubit is</a> does the measurement arithmetic. <a href="../guides/qubit-hardware-compared.html">The hardware comparison</a> refuses to rank unlike machines by qubit count. <a href="../guides/how-to-read-a-quantum-claim.html">How to read a claim</a> is the method behind the attributions on the news pages. If a topic page and a guide disagree, the guide is the definition and the news page is a dated report. Both show their sources.</p>
<p>One story can sit behind more than one door, and the doors are not copies. Take Quantinuum's Helios figure. The Quantinuum page is every story whose title or summary names that company. The error-correction page is every story about codes, decoders and logical qubits, including papers that never mention Quantinuum. The hardware category is where that particular story was filed on the day, because the subject was a machine. Open the door that matches the question you arrived with. If you open all three and the cards repeat, that is the index doing its job, not three articles pasted together.</p>
<p>You will not find a price target, a buy recommendation, or a private document here. If a topic looks thin, that means we have not published many matching stories, not that we padded the list. The photonic page is the current example: three items, and the introduction tells you they are a loss measurement, a partnership and a revenue report.</p>
"""
