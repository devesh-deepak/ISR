// Before/after image comparison.
// Markup: <div class="bb-compare" markdown="0"><img class="no-lightbox" …><img class="no-lightbox" …></div>
// The first image is shown on the left of the divider, the second on the right.
(function () {
  function init(root) {
    root.querySelectorAll(".bb-compare:not([data-bb-ready])").forEach(function (box) {
      box.setAttribute("data-bb-ready", "");
      var range = document.createElement("input");
      range.type = "range";
      range.min = "0";
      range.max = "100";
      range.value = "50";
      range.className = "bb-compare__range";
      var imgs = box.querySelectorAll("img");
      var left = imgs[0] ? imgs[0].alt : "left image";
      var right = imgs[1] ? imgs[1].alt : "right image";
      range.setAttribute("aria-label", "Divider position: " + left + " on the left, " + right + " on the right");
      range.addEventListener("input", function () {
        box.style.setProperty("--pos", range.value + "%");
      });
      box.appendChild(range);
    });
  }
  if (typeof document$ !== "undefined") {
    document$.subscribe(function () { init(document); });
  } else {
    document.addEventListener("DOMContentLoaded", function () { init(document); });
  }
})();
