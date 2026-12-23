(function () {
  var form = document.getElementById("qcd-filters");
  var table = document.getElementById("qcd-table");
  var dataEl = document.getElementById("qcd-data");
  if (!form || !table || !dataEl) return;

  form.hidden = false;
  var copyBtn = document.getElementById("qcd-copy");
  var csvBtn = document.getElementById("qcd-csv");
  var linkBtn = document.getElementById("qcd-link");
  if (copyBtn) copyBtn.hidden = false;
  if (csvBtn) csvBtn.hidden = false;
  if (linkBtn) linkBtn.hidden = false;

  var data = JSON.parse(dataEl.textContent);
  var byId = {};
  data.processors.forEach(function (p) { byId[p.id] = p; });

  var rows = Array.prototype.slice.call(table.querySelectorAll("tbody tr"));
  var cards = Array.prototype.slice.call(document.querySelectorAll(".qcd-card"));
  var status = document.getElementById("qcd-status");
  var empty = document.getElementById("qcd-shortlist-empty");
  var list = document.getElementById("qcd-shortlist-list");
  var live = document.getElementById("qcd-live");

  function params() {
    return new URLSearchParams(location.search);
  }

  function selectedIds() {
    var ids = [];
    rows.forEach(function (row) {
      var box = row.querySelector('input[name="pick"]');
      if (box && box.checked) ids.push(row.getAttribute("data-id"));
    });
    return ids;
  }

  function setChecks(ids) {
    var want = {};
    ids.forEach(function (id) { want[id] = true; });
    document.querySelectorAll('input[name="pick"], input[name="pick-card"]').forEach(function (box) {
      box.checked = !!want[box.value];
    });
  }

  function applyFromUrl() {
    var q = params();
    ["modality", "paradigm", "cloud", "free", "qubits", "sort"].forEach(function (key) {
      var el = form.elements[key];
      if (el && q.has(key)) el.value = q.get(key);
    });
    var pick = (q.get("pick") || "").split(",").map(function (s) { return s.trim(); }).filter(Boolean);
    setChecks(pick);
  }

  function writeUrl() {
    var q = new URLSearchParams();
    ["modality", "paradigm", "cloud", "free", "qubits", "sort"].forEach(function (key) {
      var el = form.elements[key];
      if (!el) return;
      var v = el.value;
      if (!v || (key === "qubits" && v === "0") || (key === "sort" && v === "name")) return;
      q.set(key, v);
    });
    var ids = selectedIds();
    if (ids.length) q.set("pick", ids.join(","));
    var next = location.pathname + (q.toString() ? "?" + q.toString() : "") + location.hash;
    history.replaceState(null, "", next);
  }

  function matches(el) {
    var modality = form.elements.modality.value;
    var paradigm = form.elements.paradigm.value;
    var cloud = form.elements.cloud.value;
    var free = form.elements.free.value;
    var minQ = parseInt(form.elements.qubits.value || "0", 10);
    if (modality && el.getAttribute("data-modality") !== modality) return false;
    if (paradigm && el.getAttribute("data-paradigm") !== paradigm) return false;
    if (cloud && (" " + el.getAttribute("data-clouds") + " ").indexOf(" " + cloud + " ") < 0) return false;
    var route = el.getAttribute("data-free");
    if (free === "yes" && route === "paid") return false;
    if (free === "yes" && route === "account") return false;
    if (free === "paid" && route !== "paid" && route !== "account") return false;
    if (minQ && parseInt(el.getAttribute("data-qubits"), 10) < minQ) return false;
    return true;
  }

  function sortRows() {
    var key = form.elements.sort.value;
    var tbody = table.tBodies[0];
    var sorted = rows.slice().sort(function (a, b) {
      if (key === "qubits") {
        return parseInt(b.getAttribute("data-qubits"), 10) - parseInt(a.getAttribute("data-qubits"), 10);
      }
      if (key === "sample") {
        var as = a.getAttribute("data-sample");
        var bs = b.getAttribute("data-sample");
        if (as == null && bs == null) return 0;
        if (as == null) return 1;
        if (bs == null) return -1;
        return parseFloat(as) - parseFloat(bs);
      }
      return a.getAttribute("data-id").localeCompare(b.getAttribute("data-id"));
    });
    sorted.forEach(function (row) { tbody.appendChild(row); });
    var notes = document.getElementById("processor-notes");
    if (notes) {
      sorted.forEach(function (row) {
        var card = document.querySelector('.qcd-card[data-id="' + row.getAttribute("data-id") + '"]');
        if (card) notes.appendChild(card);
      });
    }
  }

  function renderShortlist() {
    var ids = selectedIds();
    list.innerHTML = "";
    if (!ids.length) {
      empty.hidden = false;
      return;
    }
    empty.hidden = true;
    ids.forEach(function (id) {
      var p = byId[id];
      if (!p) return;
      var li = document.createElement("li");
      li.textContent = p.name + " · " + p.qubits + " · " + p.clouds + " · " + p.sample;
      list.appendChild(li);
    });
  }

  function refresh() {
    var shown = 0;
    rows.forEach(function (row) {
      var ok = matches(row);
      row.hidden = !ok;
      if (ok) shown += 1;
    });
    cards.forEach(function (card) {
      card.hidden = !matches(card);
    });
    sortRows();
    if (status) status.textContent = "Showing " + shown + " of " + rows.length + " processors.";
    renderShortlist();
    writeUrl();
  }

  function csvEscape(v) {
    v = String(v == null ? "" : v);
    if (/[",\n]/.test(v)) return '"' + v.replace(/"/g, '""') + '"';
    return v;
  }

  function shortlistRows() {
    return selectedIds().map(function (id) { return byId[id]; }).filter(Boolean);
  }

  function shortlistText() {
    var lines = ["Quantum cloud directory shortlist, verified " + data.verified];
    shortlistRows().forEach(function (p) {
      lines.push(p.name + " | " + p.modality + " | " + p.qubits + " | " + p.clouds + " | " + p.free + " | " + p.sample);
    });
    lines.push(location.origin + location.pathname + location.search);
    return lines.join("\n");
  }

  function downloadCsv() {
    var header = ["id", "name", "vendor", "modality", "paradigm", "qubits", "clouds", "access", "billing", "price", "sample", "sample_detail"];
    var lines = [header.join(",")];
    shortlistRows().forEach(function (p) {
      lines.push([p.id, p.name, p.vendor, p.modality, p.paradigm, p.qubits, p.clouds, p.free, p.billing, p.price, p.sample, p.sample_detail].map(csvEscape).join(","));
    });
    var blob = new Blob([lines.join("\n")], { type: "text/csv;charset=utf-8" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "quantum-cloud-shortlist.csv";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 500);
  }

  function say(msg) {
    if (live) live.textContent = msg;
  }

  form.addEventListener("input", refresh);
  form.addEventListener("reset", function (e) {
    e.preventDefault();
    ["modality", "paradigm", "cloud", "free"].forEach(function (key) {
      if (form.elements[key]) form.elements[key].value = "";
    });
    if (form.elements.qubits) form.elements.qubits.value = "0";
    if (form.elements.sort) form.elements.sort.value = "name";
    refresh();
  });

  document.addEventListener("change", function (e) {
    var t = e.target;
    if (!t || (t.name !== "pick" && t.name !== "pick-card")) return;
    document.querySelectorAll('input[value="' + t.value + '"][name="pick"], input[value="' + t.value + '"][name="pick-card"]').forEach(function (box) {
      box.checked = t.checked;
    });
    renderShortlist();
    writeUrl();
  });

  if (copyBtn) copyBtn.addEventListener("click", function () {
    var text = shortlistText();
    if (!selectedIds().length) { say("Shortlist is empty."); return; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { say("Shortlist copied."); }).catch(function () { say("Copy failed."); });
    } else {
      say(text);
    }
  });
  if (csvBtn) csvBtn.addEventListener("click", function () {
    if (!selectedIds().length) { say("Shortlist is empty."); return; }
    downloadCsv();
    say("CSV downloaded.");
  });
  if (linkBtn) linkBtn.addEventListener("click", function () {
    writeUrl();
    var href = location.href;
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(href).then(function () { say("Share link copied."); }).catch(function () { say(href); });
    } else {
      say(href);
    }
  });

  applyFromUrl();
  refresh();
})();
