// Before/after image comparison.
//
// Markup (see the style guide):
//   <figure class="bb-compare" markdown="0">
//     <div class="bb-compare__stage">
//       <img class="no-lightbox" src="…" alt="…" data-label="Bicubic ×4">   (left of the divider)
//       <img class="no-lightbox" src="…" alt="…" data-label="Original">     (right of the divider)
//     </div>
//     <figcaption>Left: … Right: …</figcaption>
//   </figure>
//
// Without JavaScript the two images simply sit side by side. This script stacks them, adds labels and a handle,
// and lets readers drag (mouse, pen, or touch) or use the arrow keys. Vertical swipes still scroll the page.
(function () {
  var HANDLE_SVG =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" ' +
    'd="M8.5 7 3.5 12l5 5V7zm7 0v10l5-5-5-5z"/></svg>';

  function span(className, text) {
    var node = document.createElement("span");
    node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function enhance(figure) {
    var stage = figure.querySelector(".bb-compare__stage");
    var images = stage ? stage.querySelectorAll("img") : [];
    if (!stage || images.length < 2 || figure.classList.contains("bb-compare--js")) return;
    figure.classList.add("bb-compare--js");

    var leftLabel = images[0].getAttribute("data-label") || images[0].alt;
    var rightLabel = images[1].getAttribute("data-label") || images[1].alt;
    var handle = span("bb-compare__handle");
    handle.innerHTML = HANDLE_SVG;
    var range = document.createElement("input");
    range.type = "range";
    range.min = "0";
    range.max = "100";
    range.step = "1";
    range.value = "50";
    range.className = "bb-compare__range";
    range.setAttribute("aria-label", "Divider position: " + leftLabel + " on the left, " + rightLabel + " on the right");

    stage.appendChild(span("bb-compare__divider"));
    stage.appendChild(handle);
    stage.appendChild(span("bb-compare__label bb-compare__label--left", leftLabel));
    stage.appendChild(span("bb-compare__label bb-compare__label--right", rightLabel));
    stage.appendChild(range);

    function setPosition(percent) {
      var p = Math.max(0, Math.min(100, percent));
      stage.style.setProperty("--pos", p + "%");
      range.value = String(Math.round(p));
    }

    function fromPointer(event) {
      var box = stage.getBoundingClientRect();
      if (box.width > 0) setPosition((100 * (event.clientX - box.left)) / box.width);
    }

    var dragging = false;
    stage.addEventListener("pointerdown", function (event) {
      if (event.button !== 0) return;
      dragging = true;
      if (stage.setPointerCapture) stage.setPointerCapture(event.pointerId);
      fromPointer(event);
    });
    stage.addEventListener("pointermove", function (event) {
      if (dragging) fromPointer(event);
    });
    ["pointerup", "pointercancel", "lostpointercapture"].forEach(function (type) {
      stage.addEventListener(type, function () {
        dragging = false;
      });
    });
    range.addEventListener("input", function () {
      setPosition(Number(range.value));
    });
    setPosition(50);
  }

  function init() {
    document.querySelectorAll(".bb-compare").forEach(enhance);
  }

  if (typeof document$ !== "undefined") {
    document$.subscribe(init); // Material's instant navigation
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
