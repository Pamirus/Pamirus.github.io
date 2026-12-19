/* Station Shift website: opens the closed box that holds the place a link points to (a section of the guide or the jobs, or a
   heading inside one), on load, when the address changes and when a link to the same place is tapped again. Without it the
   boxes stay closed and every title shows. It also plays the short clip of a job's box while the box is open and pauses it when
   the box closes (the clips are not loaded before: preload="none"); under reduced motion the poster stays. */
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
  var calm = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  // A box's toggle event does not bubble: listen in the capture phase.
  document.addEventListener("toggle", function (event) {
    var box = event.target;
    if (!box || box.tagName !== "DETAILS") return;
    var clips = box.querySelectorAll("video.jobclip");
    for (var i = 0; i < clips.length; i++) {
      if (box.open && !calm) {
        var started = clips[i].play();
        if (started && started.catch) started.catch(function () {});
      } else {
        clips[i].pause();
      }
    }
  }, true);
  show(location.hash);
})();
