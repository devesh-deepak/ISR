// Page enhancements for Beyond Bicubic.
//
// 1. Before/after comparison. Markup (see the style guide):
//      <figure class="bb-compare" markdown="0">
//        <div class="bb-compare__stage">
//          <img class="no-lightbox" src="…" alt="…" data-label="Bicubic ×4">   (left of the divider)
//          <img class="no-lightbox" src="…" alt="…" data-label="Original">     (right of the divider)
//        </div>
//        <figcaption>…</figcaption>
//      </figure>
//    Without JavaScript the two images sit side by side. With it, they are stacked, with labels and a handle that
//    readers drag (mouse, pen, or touch) or move with the arrow keys. Vertical swipes still scroll the page.
//
// 2. Scrolling regions (wide code, tables, swipeable galleries) become keyboard-focusable, so keyboard users can
//    scroll them too.
//
// 3. Screen-reader fixes for the theme's landmarks: names for the search dialog and for the navigation of a
//    section that has its own index page, and no "navigation" landmark around each code block's copy button.
//
// 4. The site name in the header links to the home page, like the logo next to it.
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

  function enhanceComparison(figure) {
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

    // The instruction only makes sense once the slider works, so it is added here rather than in the page.
    var caption = figure.querySelector("figcaption");
    if (caption) {
      var target = caption.querySelector("span") || caption;
      target.appendChild(document.createTextNode(" Drag the handle, or select it and use the arrow keys."));
    }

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

  function makeScrollRegionsFocusable() {
    var selector = ".md-typeset pre > code, .md-typeset__scrollwrap, .bb-gallery__row";
    document.querySelectorAll(selector).forEach(function (region) {
      var scrolls = region.scrollWidth > region.clientWidth + 1;
      if (scrolls && !region.hasAttribute("tabindex")) {
        region.setAttribute("tabindex", "0");
        if (!region.hasAttribute("aria-label")) {
          var label = region.classList.contains("bb-gallery__row") ? "Images, scroll sideways" : "Scrollable content";
          region.setAttribute("aria-label", label);
          if (!region.hasAttribute("role")) region.setAttribute("role", "region");
        }
      }
    });
  }

  function nameLandmarks() {
    var search = document.querySelector(".md-search[role='dialog']");
    if (search && !search.hasAttribute("aria-label")) search.setAttribute("aria-label", "Search");
    document.querySelectorAll("nav.md-nav[aria-labelledby]").forEach(function (nav) {
      var label = document.getElementById(nav.getAttribute("aria-labelledby"));
      var title = nav.querySelector(".md-nav__title");
      if (label && !label.textContent.trim() && title && title.textContent.trim()) {
        nav.removeAttribute("aria-labelledby");
        nav.setAttribute("aria-label", title.textContent.trim());
      }
    });
    document.querySelectorAll("nav.md-code__nav:not([role])").forEach(function (nav) {
      nav.setAttribute("role", "none");
    });
  }

  function linkSiteName() {
    var logo = document.querySelector(".md-header__button.md-logo");
    var name = document.querySelector(".md-header__title .md-header__topic:first-child .md-ellipsis");
    if (!logo || !name || name.querySelector("a")) return;
    var link = document.createElement("a");
    link.className = "bb-site-name";
    link.href = logo.getAttribute("href");
    while (name.firstChild) link.appendChild(name.firstChild);
    name.appendChild(link);
  }

  function init() {
    document.querySelectorAll(".bb-compare").forEach(enhanceComparison);
    makeScrollRegionsFocusable();
    nameLandmarks();
    linkSiteName();
  }

  var resizeTimer;
  window.addEventListener("resize", function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(makeScrollRegionsFocusable, 200);
  });

  if (typeof document$ !== "undefined") {
    document$.subscribe(init); // Material's instant navigation
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
