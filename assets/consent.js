(function () {
  var K = "mtm-analytics-consent";
  var ID = window.GA_ID || "G-RSKRTQEZNW";
  var CF = window.CF_BEACON_TOKEN || "";
  var loaded = false;

  function cleanPageLocation() {
    try {
      return location.origin + location.pathname;
    } catch (e) {
      return undefined;
    }
  }

  function clearGa() {
    document.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (n.indexOf("_ga") === 0) {
        ["", ";domain=." + location.hostname, ";domain=" + location.hostname].forEach(function (d) {
          document.cookie = n + "=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/" + d;
        });
      }
    });
  }

  function loadBeacon() {
    if (!CF || document.querySelector("script[data-cf-beacon]")) return;
    var b = document.createElement("script");
    b.defer = true;
    b.src = "https://static.cloudflareinsights.com/beacon.min.js";
    b.setAttribute("data-cf-beacon", JSON.stringify({ token: CF }));
    document.body.appendChild(b);
  }

  function load() {
    if (loaded) return;
    loaded = true;
    if (typeof gtag === "function") {
      gtag("consent", "update", {
        ad_storage: "denied",
        ad_user_data: "denied",
        ad_personalization: "denied",
        analytics_storage: "granted"
      });
    }
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
    if (typeof gtag === "function") {
      gtag("js", new Date());
      gtag("config", ID, {
        anonymize_ip: true,
        page_location: cleanPageLocation()
      });
    }
    loadBeacon();
  }

  function deny() {
    try {
      localStorage.setItem(K, "denied");
    } catch (e) {}
    if (typeof gtag === "function") {
      gtag("consent", "update", {
        ad_storage: "denied",
        ad_user_data: "denied",
        ad_personalization: "denied",
        analytics_storage: "denied"
      });
    }
    clearGa();
  }

  function close() {
    var b = document.getElementById("mtm-consent");
    if (b) b.remove();
  }

  function show() {
    if (document.getElementById("mtm-consent")) return;
    var b = document.createElement("div");
    b.id = "mtm-consent";
    b.setAttribute("role", "dialog");
    b.setAttribute("aria-modal", "true");
    b.setAttribute("aria-live", "polite");
    b.setAttribute("aria-label", "Cookie consent");
    b.innerHTML =
      "<p>We use Google Analytics and, if configured, Cloudflare Web Analytics only if you agree. " +
      '<a href="/privacy.html">Privacy policy</a></p>' +
      '<div class="mtm-consent-actions">' +
      '<button type="button" class="rej">Reject</button> ' +
      '<button type="button" class="acc">Accept</button></div>';
    b.style.cssText =
      "position:fixed;left:12px;right:12px;bottom:12px;z-index:9999;max-width:640px;margin:0 auto;" +
      "background:#111827;color:#f9fafb;padding:14px 16px;border-radius:10px;" +
      "box-shadow:0 6px 24px rgba(0,0,0,.3);font:15px/1.45 system-ui,sans-serif;" +
      "display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between";
    b.querySelector("p").style.margin = "0";
    b.querySelector("a").style.color = "#93c5fd";
    var actions = b.querySelector(".mtm-consent-actions");
    actions.style.cssText = "display:flex;gap:8px;flex-wrap:wrap";
    [].forEach.call(b.querySelectorAll("button"), function (x) {
      x.style.cssText =
        "font:inherit;min-width:6.5rem;padding:8px 14px;border-radius:6px;cursor:pointer;" +
        (x.className === "acc"
          ? "border:1px solid #2563eb;background:#2563eb;color:#fff"
          : "border:1px solid #9ca3af;background:transparent;color:#f9fafb");
    });
    b.querySelector(".acc").onclick = function () {
      try {
        localStorage.setItem(K, "granted");
      } catch (e) {}
      close();
      load();
    };
    b.querySelector(".rej").onclick = function () {
      deny();
      close();
    };
    document.body.appendChild(b);
    b.querySelector(".rej").focus({ preventScroll: true });
  }

  function gpcReject() {
    try {
      return navigator.globalPrivacyControl === true;
    } catch (e) {
      return false;
    }
  }

  var v = null;
  try {
    v = localStorage.getItem(K);
  } catch (e) {}

  if (gpcReject()) {
    deny();
  } else if (v === "granted") {
    load();
  } else if (v !== "denied") {
    show();
  }

  document.addEventListener("click", function (e) {
    var t = e.target.closest && e.target.closest("[data-consent-open]");
    if (t) {
      e.preventDefault();
      show();
    }
  });
})();
