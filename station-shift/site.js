/* Station Shift website: opens the closed box that holds the place a link points to (a section of the guide or the jobs, or a
   heading inside one), on load, when the address changes and when a link to the same place is tapped again. Without it the
   boxes stay closed and every title shows. */
(function () {
  function show(hash) {
    if (!hash || hash.length < 2) return;
    var target;
    try { target = document.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) { return; }
    if (!target) return;
    var opened = false;
    for (var node = target; node; node = node.parentElement) {
      if (node.tagName === "DETAILS" && !node.open) { node.open = true; opened = true; }
    }
    if (opened) target.scrollIntoView();
  }
  window.addEventListener("hashchange", function () { show(location.hash); });
  document.addEventListener("click", function (event) {
    var link = event.target.closest ? event.target.closest('a[href^="#"]') : null;
    if (link) show(link.getAttribute("href"));
  });
  show(location.hash);
})();
