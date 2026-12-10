// Accessibility helpers for the docs (Material's markup is not changed, only completed).
// - the search dialog gets a name;
// - a table or code block that scrolls sideways is reachable by keyboard, has a name, and shows a "swipe" cue.
(function () {
  function run() {
    var dlg = document.querySelector('.md-search[role="dialog"]');
    if (dlg && !dlg.getAttribute("aria-label")) dlg.setAttribute("aria-label", "Search the documentation");

    var names = {};
    function heading(el) {
      for (var n = el; n; n = n.parentElement)
        for (var s = n.previousElementSibling; s; s = s.previousElementSibling)
          if (/^H[1-4]$/.test(s.tagName)) return s.textContent.replace(/¶/g, "").trim();
      return "";
    }
    function mark() {
      document.querySelectorAll(".md-typeset__table, .md-typeset pre").forEach(function (el) {
        var next = el.nextElementSibling, hint = next && next.classList.contains("swipe-hint") ? next : null;
        if (el.scrollWidth > el.clientWidth + 1) {
          el.tabIndex = 0; el.setAttribute("role", "region"); el.dataset.scroll = "1";
          if (!el.getAttribute("aria-label")) {
            var base = (el.matches("pre") ? "Code" : "Table") + (heading(el) ? ": " + heading(el) : "");
            names[base] = (names[base] || 0) + 1;
            el.setAttribute("aria-label", base + (names[base] > 1 ? " " + names[base] : "") + " (scrolls sideways)");
          }
          if (!hint && !el.matches("pre")) {
            var h = document.createElement("p");
            h.className = "swipe-hint"; h.setAttribute("aria-hidden", "true"); h.textContent = "Swipe sideways to see more →";
            el.after(h);
          }
        } else if (el.dataset.scroll) {
          el.removeAttribute("tabindex"); el.removeAttribute("role"); delete el.dataset.scroll;
          if (hint) hint.remove();
        }
      });
    }
    mark();
    var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(mark, 150); });
  }
  if (window.document$ && window.document$.subscribe) window.document$.subscribe(run);
  else if (document.readyState !== "loading") run(); else document.addEventListener("DOMContentLoaded", run);
})();
