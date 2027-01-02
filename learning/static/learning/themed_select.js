(function () {
  "use strict";

  var nextId = 1;
  var openInstance = null;

  function makeCaretSvg() {
    var ns = "http://www.w3.org/2000/svg";
    var svg = document.createElementNS(ns, "svg");
    svg.setAttribute("class", "themed-select-caret");
    svg.setAttribute("viewBox", "0 0 16 16");
    svg.setAttribute("width", "16");
    svg.setAttribute("height", "16");
    svg.setAttribute("aria-hidden", "true");
    var path = document.createElementNS(ns, "path");
    path.setAttribute("d", "M4 6l4 4 4-4");
    path.setAttribute("fill", "none");
    path.setAttribute("stroke", "currentColor");
    path.setAttribute("stroke-width", "1.8");
    path.setAttribute("stroke-linecap", "round");
    path.setAttribute("stroke-linejoin", "round");
    svg.appendChild(path);
    return svg;
  }

  function makeCheckSvg() {
    var ns = "http://www.w3.org/2000/svg";
    var svg = document.createElementNS(ns, "svg");
    svg.setAttribute("class", "themed-select-check");
    svg.setAttribute("viewBox", "0 0 16 16");
    svg.setAttribute("width", "15");
    svg.setAttribute("height", "15");
    svg.setAttribute("aria-hidden", "true");
    var path = document.createElementNS(ns, "path");
    path.setAttribute("d", "M3.2 8.4l3 3 6.6-6.8");
    path.setAttribute("fill", "none");
    path.setAttribute("stroke", "currentColor");
    path.setAttribute("stroke-width", "2");
    path.setAttribute("stroke-linecap", "round");
    path.setAttribute("stroke-linejoin", "round");
    svg.appendChild(path);
    return svg;
  }

  function closeOpen(returnFocus) {
    if (openInstance) {
      openInstance.close(returnFocus);
    }
  }

  document.addEventListener("pointerdown", function (event) {
    if (openInstance && !openInstance.wrapper.contains(event.target)) {
      openInstance.close(false);
    }
  });

  function enhanceSelect(nativeSelect) {
    if (!nativeSelect || nativeSelect.dataset.themedSelectReady === "1") return;
    if (nativeSelect.multiple) return;
    nativeSelect.dataset.themedSelectReady = "1";

    var uid = "ts-" + nextId++;
    var listboxId = uid + "-listbox";
    var valueId = uid + "-value";
    var isSearchable =
      nativeSelect.hasAttribute("data-searchable") || nativeSelect.options.length >= 10;

    var wrapper = document.createElement("div");
    wrapper.className = "themed-select";

    var parent = nativeSelect.parentNode;
    parent.insertBefore(wrapper, nativeSelect);
    wrapper.appendChild(nativeSelect);
    nativeSelect.classList.add("themed-select-native");
    nativeSelect.tabIndex = -1;
    nativeSelect.setAttribute("aria-hidden", "true");

    var trigger = document.createElement("button");
    trigger.type = "button";
    trigger.className = "themed-select-trigger";
    trigger.setAttribute("role", "combobox");
    trigger.setAttribute("aria-haspopup", "listbox");
    trigger.setAttribute("aria-expanded", "false");
    trigger.setAttribute("aria-controls", listboxId);
    if (nativeSelect.disabled) {
      trigger.disabled = true;
    }

    var valueEl = document.createElement("span");
    valueEl.id = valueId;
    valueEl.className = "themed-select-value";
    trigger.appendChild(valueEl);
    trigger.appendChild(makeCaretSvg());
    wrapper.appendChild(trigger);

    // Wire up <label for="..."> or aria-label cleanly.
    var labelEl = nativeSelect.id
      ? document.querySelector('label[for="' + nativeSelect.id.replace(/"/g, '\\"') + '"]')
      : null;
    if (labelEl) {
      if (!labelEl.id) {
        labelEl.id = uid + "-label";
      }
      trigger.setAttribute("aria-labelledby", labelEl.id + " " + valueId);
      labelEl.addEventListener("click", function (event) {
        event.preventDefault();
        if (!trigger.disabled) {
          trigger.focus();
        }
      });
    } else if (nativeSelect.getAttribute("aria-label")) {
      trigger.setAttribute("aria-label", nativeSelect.getAttribute("aria-label"));
    }

    var panel = document.createElement("div");
    panel.className = "themed-select-panel";
    panel.hidden = true;

    var searchInput = null;
    if (isSearchable) {
      var searchWrap = document.createElement("div");
      searchWrap.className = "themed-select-search-wrap";
      searchInput = document.createElement("input");
      searchInput.type = "search";
      searchInput.className = "themed-select-search";
      searchInput.placeholder =
        nativeSelect.getAttribute("data-search-placeholder") || "Filter options…";
      searchInput.setAttribute("role", "combobox");
      searchInput.setAttribute("aria-expanded", "true");
      searchInput.setAttribute("aria-autocomplete", "list");
      searchInput.setAttribute("aria-label", "Filter options");
      searchInput.setAttribute("aria-controls", listboxId);
      searchInput.setAttribute("autocomplete", "off");
      searchWrap.appendChild(searchInput);
      panel.appendChild(searchWrap);
    }

    var listbox = document.createElement("ul");
    listbox.id = listboxId;
    listbox.className = "themed-select-list";
    listbox.setAttribute("role", "listbox");
    panel.appendChild(listbox);

    var emptyEl = document.createElement("div");
    emptyEl.className = "themed-select-empty";
    emptyEl.textContent = "No matching options.";
    emptyEl.hidden = true;
    panel.appendChild(emptyEl);

    wrapper.appendChild(panel);

    var optionNodes = [];
    var optionMeta = [];
    var activeIndex = -1;
    var isOpen = false;

    function buildOptions() {
      listbox.textContent = "";
      optionNodes = [];
      optionMeta = [];
      var frag = document.createDocumentFragment();
      for (var i = 0; i < nativeSelect.options.length; i++) {
        var opt = nativeSelect.options[i];
        var li = document.createElement("li");
        li.id = uid + "-opt-" + i;
        li.className = "themed-select-option";
        li.setAttribute("role", "option");
        li.dataset.index = String(i);
        li.dataset.value = opt.value;
        li.setAttribute("aria-selected", opt.selected ? "true" : "false");
        if (opt.disabled) {
          li.setAttribute("aria-disabled", "true");
        }

        var textSpan = document.createElement("span");
        textSpan.className = "themed-select-option-text";
        textSpan.textContent = opt.textContent;
        li.appendChild(textSpan);
        li.appendChild(makeCheckSvg());

        frag.appendChild(li);
        optionNodes.push(li);
        optionMeta.push({
          index: i,
          value: opt.value,
          text: opt.textContent,
          search: opt.textContent.toLowerCase(),
          disabled: opt.disabled,
        });
      }
      listbox.appendChild(frag);
      syncFromNative();
    }

    function syncFromNative() {
      var selectedIdx = nativeSelect.selectedIndex;
      var selectedOpt = selectedIdx >= 0 ? nativeSelect.options[selectedIdx] : null;
      valueEl.textContent = selectedOpt ? selectedOpt.textContent : "";
      for (var i = 0; i < optionNodes.length; i++) {
        var isSelected = i === selectedIdx;
        optionNodes[i].setAttribute("aria-selected", isSelected ? "true" : "false");
      }
      trigger.disabled = nativeSelect.disabled;
    }

    function visibleIndices() {
      var result = [];
      for (var i = 0; i < optionNodes.length; i++) {
        if (!optionNodes[i].hidden && !optionMeta[i].disabled) {
          result.push(i);
        }
      }
      return result;
    }

    function setActive(index, scroll) {
      if (activeIndex >= 0 && optionNodes[activeIndex]) {
        optionNodes[activeIndex].classList.remove("is-active");
      }
      activeIndex = index;
      var targetControl = searchInput && isOpen ? searchInput : trigger;
      if (index >= 0 && optionNodes[index]) {
        optionNodes[index].classList.add("is-active");
        targetControl.setAttribute("aria-activedescendant", optionNodes[index].id);
        trigger.setAttribute("aria-activedescendant", optionNodes[index].id);
        if (scroll) {
          optionNodes[index].scrollIntoView({ block: "nearest" });
        }
      } else {
        targetControl.removeAttribute("aria-activedescendant");
        trigger.removeAttribute("aria-activedescendant");
      }
    }

    function applyFilter(query) {
      var needle = (query || "").trim().toLowerCase();
      var firstVisible = -1;
      var count = 0;
      for (var i = 0; i < optionMeta.length; i++) {
        var match = !needle || optionMeta[i].search.indexOf(needle) !== -1;
        optionNodes[i].hidden = !match;
        if (match) {
          count++;
          if (firstVisible === -1 && !optionMeta[i].disabled) {
            firstVisible = i;
          }
        }
      }
      emptyEl.hidden = count > 0;
      if (activeIndex === -1 || !optionNodes[activeIndex] || optionNodes[activeIndex].hidden) {
        setActive(firstVisible, true);
      }
    }

    function positionPanel() {
      panel.removeAttribute("data-placement");
      panel.removeAttribute("data-align");
      var rect = trigger.getBoundingClientRect();
      var spaceBelow = window.innerHeight - rect.bottom;
      var spaceAbove = rect.top;
      if (spaceBelow < 260 && spaceAbove > spaceBelow) {
        panel.setAttribute("data-placement", "top");
      }
      var desiredWidth = Math.max(rect.width, 280);
      if (rect.left + desiredWidth > window.innerWidth - 16 && rect.right > desiredWidth) {
        panel.setAttribute("data-align", "right");
      }
    }

    function selectIndex(index) {
      if (index < 0 || index >= nativeSelect.options.length) return;
      if (optionMeta[index].disabled) return;
      var changed = nativeSelect.selectedIndex !== index;
      nativeSelect.selectedIndex = index;
      syncFromNative();
      if (changed) {
        nativeSelect.dispatchEvent(new Event("change", { bubbles: true }));
      }
      close(true);
    }

    function open() {
      if (isOpen || trigger.disabled) return;
      closeOpen(false);
      isOpen = true;
      openInstance = instance;
      wrapper.classList.add("is-open");
      trigger.setAttribute("aria-expanded", "true");
      panel.hidden = false;
      if (searchInput) {
        searchInput.value = "";
        applyFilter("");
      }
      positionPanel();
      var startIdx = nativeSelect.selectedIndex >= 0 ? nativeSelect.selectedIndex : 0;
      if (optionNodes[startIdx] && optionNodes[startIdx].hidden) {
        var vis = visibleIndices();
        startIdx = vis.length ? vis[0] : -1;
      }
      setActive(startIdx, true);
      if (searchInput) {
        searchInput.focus({ preventScroll: true });
      }
    }

    function close(returnFocus) {
      if (!isOpen) return;
      isOpen = false;
      if (openInstance === instance) {
        openInstance = null;
      }
      wrapper.classList.remove("is-open");
      trigger.setAttribute("aria-expanded", "false");
      panel.hidden = true;
      setActive(-1, false);
      if (returnFocus) {
        trigger.focus({ preventScroll: true });
      }
    }

    function moveActive(delta) {
      var vis = visibleIndices();
      if (!vis.length) return;
      var pos = vis.indexOf(activeIndex);
      if (pos === -1) {
        setActive(delta > 0 ? vis[0] : vis[vis.length - 1], true);
        return;
      }
      var nextPos = pos + delta;
      if (nextPos < 0) nextPos = 0;
      if (nextPos >= vis.length) nextPos = vis.length - 1;
      setActive(vis[nextPos], true);
    }

    function handleKeydown(event, inSearch) {
      var key = event.key;
      if (key === "ArrowDown") {
        event.preventDefault();
        if (!isOpen) open();
        else moveActive(1);
      } else if (key === "ArrowUp") {
        event.preventDefault();
        if (!isOpen) open();
        else moveActive(-1);
      } else if (key === "Home" && isOpen) {
        if (!inSearch) {
          event.preventDefault();
          var firstVis = visibleIndices();
          if (firstVis.length) setActive(firstVis[0], true);
        }
      } else if (key === "End" && isOpen) {
        if (!inSearch) {
          event.preventDefault();
          var lastVis = visibleIndices();
          if (lastVis.length) setActive(lastVis[lastVis.length - 1], true);
        }
      } else if (key === "Enter") {
        if (isOpen) {
          event.preventDefault();
          if (activeIndex >= 0) selectIndex(activeIndex);
        }
      } else if (key === " ") {
        if (!inSearch) {
          event.preventDefault();
          if (!isOpen) open();
          else if (activeIndex >= 0) selectIndex(activeIndex);
        }
      } else if (key === "Escape" && isOpen) {
        event.preventDefault();
        event.stopPropagation();
        close(true);
      } else if (key === "Tab" && isOpen) {
        close(false);
      }
    }

    trigger.addEventListener("click", function () {
      if (isOpen) close(true);
      else open();
    });
    trigger.addEventListener("keydown", function (event) {
      handleKeydown(event, false);
    });

    if (searchInput) {
      searchInput.addEventListener("input", function () {
        applyFilter(searchInput.value);
      });
      searchInput.addEventListener("keydown", function (event) {
        handleKeydown(event, true);
      });
    }

    listbox.addEventListener("mousemove", function (event) {
      var li = event.target.closest(".themed-select-option");
      if (!li || li.hidden) return;
      var idx = parseInt(li.dataset.index, 10);
      if (!isNaN(idx) && idx !== activeIndex && !optionMeta[idx].disabled) {
        setActive(idx, false);
      }
    });

    listbox.addEventListener("click", function (event) {
      var li = event.target.closest(".themed-select-option");
      if (!li || li.hidden) return;
      var idx = parseInt(li.dataset.index, 10);
      if (!isNaN(idx)) selectIndex(idx);
    });

    nativeSelect.addEventListener("change", syncFromNative);
    if (nativeSelect.form) {
      nativeSelect.form.addEventListener("reset", function () {
        window.setTimeout(syncFromNative, 0);
      });
    }

    function focusIfHashed() {
      if (nativeSelect.id && window.location.hash === "#" + nativeSelect.id && !trigger.disabled) {
        trigger.focus({ preventScroll: false });
      }
    }

    var instance = { wrapper: wrapper, close: close };
    buildOptions();

    nativeSelect.addEventListener("focus", function () {
      if (!trigger.disabled) {
        trigger.focus({ preventScroll: false });
      }
    });
    focusIfHashed();
    if (document.readyState !== "complete") {
      window.addEventListener("load", focusIfHashed, { once: true });
    }
    window.addEventListener("hashchange", focusIfHashed);
  }

  function init() {
    var selects = document.querySelectorAll("select[data-themed-select]");
    for (var i = 0; i < selects.length; i++) {
      enhanceSelect(selects[i]);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
