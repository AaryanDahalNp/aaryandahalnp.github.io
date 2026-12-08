/* Two small enhancements. The site works without this file: nothing here is needed to read or navigate.
   1. On the homepage, highlight the header link for the section you are scrolled to.
   2. In the hero chart, show which person a dot is when you hover or tap it. */
(function () {
  "use strict";

  // 1. Scroll highlight
  var links = document.querySelectorAll('.site-header a[href^="/#"]');
  if (links.length && "IntersectionObserver" in window && document.getElementById("work")) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute("href").slice(2)] = a; });
    var seen = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (a) { a.classList.remove("is-active"); });
        var link = byId[entry.target.id];
        if (link) link.classList.add("is-active");
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    Object.keys(byId).forEach(function (id) {
      var section = document.getElementById(id);
      if (section) seen.observe(section);
    });
  }

  // 2. Hero chart readout
  var readout = document.getElementById("plot-readout");
  var dots = document.querySelectorAll(".hero-plot .c");
  if (readout && dots.length) {
    var fallback = readout.getAttribute("data-default");
    var show = function (dot) {
      readout.textContent = "Person " + dot.getAttribute("data-person") + ": macro-F1 " + dot.getAttribute("data-score");
      dots.forEach(function (d) { d.classList.toggle("on", d === dot); });
    };
    var reset = function () {
      readout.textContent = fallback;
      dots.forEach(function (d) { d.classList.remove("on"); });
    };
    dots.forEach(function (dot) {
      dot.addEventListener("pointerenter", function () { show(dot); });
      dot.addEventListener("pointerdown", function () { show(dot); });
    });
    var svg = document.querySelector(".hero-plot");
    svg.addEventListener("pointerleave", reset);
  }
})();
