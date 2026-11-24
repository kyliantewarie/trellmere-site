/* Shared storefront behaviour — product cards, buy buttons, signup form, nav. */
(function () {
  "use strict";

  const products = window.TOOLFORM_PRODUCTS || [];
  const config = window.TOOLFORM_CONFIG || {};

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function buyButton(p, cls) {
    const klass = "btn btn-primary " + (cls || "");
    if (!p.buyUrl) {
      return '<span class="' + klass + ' is-disabled" title="Not published yet">Coming soon</span>' +
        '<span class="not-configured">Not published on Gumroad yet</span>';
    }
    return '<a class="' + klass + '" href="' + esc(p.buyUrl) + '" rel="noopener">Buy now →</a>';
  }

  function cardHtml(p) {
    const tags = (p.tags || []).map(function (t) { return '<span class="tag">' + esc(t) + "</span>"; }).join("");
    const badge = p.badge ? '<span class="badge">' + esc(p.badge) + "</span>" : "";
    const thumb = p.thumb
      ? '<img class="card-thumb" src="' + esc(p.thumb) + '" alt="' + esc(p.name) + ' product image" loading="lazy">' +
        ''
      : '<div class="card-thumb card-thumb-empty" aria-hidden="true">' + esc((p.name || "?").charAt(0)) + '</div>';

    return '' +
      '<article class="card accent-' + esc(p.accent || "amber") + '">' +
        thumb +
        '<div class="card-top">' +
          '<span class="card-cat">' + esc(p.category) + "</span>" + badge +
        "</div>" +
        '<h3><a href="' + esc(p.url) + '">' + esc(p.name) + "</a></h3>" +
        '<p class="tagline">' + esc(p.tagline) + "</p>" +
        '<p class="summary">' + esc(p.summary) + "</p>" +
        '<div class="tags">' + tags + "</div>" +
        '<div class="card-foot">' +
          '<div class="price">' + esc(p.price) + "<small>" + esc(p.priceNote) + "</small></div>" +
          '<a class="btn btn-ghost btn-sm" href="' + esc(p.url) + '">Details</a>' +
        "</div>" +
      "</article>";
  }

  function renderGrids() {
    document.querySelectorAll("[data-product-grid]").forEach(function (el) {
      const filter = el.getAttribute("data-product-grid");
      let list = products;
      if (filter === "featured") {
        list = products.filter(function (p) { return p.featured; });
      } else if (filter && filter !== "all") {
        list = products.filter(function (p) { return p.tags.indexOf(filter) !== -1 || p.category.toLowerCase().indexOf(filter) !== -1; });
      }
      el.innerHTML = list.map(cardHtml).join("");
    });
  }

  function renderBuySlots() {
    document.querySelectorAll("[data-buy-for]").forEach(function (el) {
      const p = products.find(function (x) { return x.id === el.getAttribute("data-buy-for"); });
      if (p) el.innerHTML = buyButton(p, el.getAttribute("data-btn-class") || "");
    });
  }

  function renderStoreLinks() {
    document.querySelectorAll("[data-store-link]").forEach(function (el) {
      if (config.storeUrl) {
        el.setAttribute("href", config.storeUrl);
        el.classList.remove("is-disabled");
      } else {
        el.setAttribute("title", "Set storeUrl in assets/products.js");
        el.classList.add("is-disabled");
      }
    });
  }

  function setActiveNav() {
    const here = location.pathname.split("/").pop() || "index.html";
    document.querySelectorAll("[data-nav]").forEach(function (a) {
      const target = a.getAttribute("data-nav");
      if (target === here || (here === "" && target === "index.html")) a.classList.add("active");
    });
  }

  function initSignup() {
    const form = document.getElementById("signup-form");
    if (!form) return;
    const msg = document.getElementById("signup-msg");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!config.signupEndpoint) {
        msg.className = "form-msg err";
        msg.textContent = "Signups are not connected yet. Set signupEndpoint in assets/products.js (see README.md).";
        return;
      }
      const email = form.querySelector('input[type="email"]').value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        msg.className = "form-msg err";
        msg.textContent = "Please enter a valid email address.";
        return;
      }
      msg.className = "form-msg";
      msg.textContent = "Sending…";
      fetch(config.signupEndpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify({ email: email, source: location.pathname })
      }).then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        msg.className = "form-msg ok";
        msg.textContent = "You're on the list. Your free cheat sheet is on its way.";
        form.reset();
      }).catch(function () {
        msg.className = "form-msg err";
        msg.textContent = "Something went wrong. Please try again in a moment.";
      });
    });
  }

  function setYear() {
    document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    renderGrids();
    renderBuySlots();
    renderStoreLinks();
    setActiveNav();
    initSignup();
    setYear();
  });
})();
