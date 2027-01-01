// Keep all headings and text visible when scripting is unavailable.
for (const chart of document.querySelectorAll(".case-chart")) {
  const panels = [...chart.querySelectorAll("section")];
  if (!panels.length) continue;
  const tabs = document.createElement("div");
  tabs.className = "card-actions";
  tabs.setAttribute("role", "tablist");
  tabs.setAttribute("aria-label", "Patient chart sections");

  function select(index) {
    panels.forEach((panel, i) => {
      const active = i === index;
      const button = tabs.children[i];
      button.className = active ? "button" : "button ghost";
      button.setAttribute("aria-selected", String(active));
      button.tabIndex = active ? 0 : -1;
      panel.hidden = !active;
    });
  }

  panels.forEach((panel, i) => {
    const heading = panel.querySelector("h3");
    const button = document.createElement("button");
    button.type = "button";
    button.id = panel.id + "-tab";
    button.textContent = heading.textContent;
    button.setAttribute("role", "tab");
    button.setAttribute("aria-controls", panel.id);
    panel.setAttribute("role", "tabpanel");
    panel.setAttribute("aria-labelledby", button.id);
    panel.tabIndex = 0;
    heading.hidden = true;
    button.addEventListener("click", () => select(i));
    button.addEventListener("keydown", (event) => {
      let next;
      switch (event.key) {
        case "Home": next = 0; break;
        case "End": next = panels.length - 1; break;
        case "ArrowRight": next = (i + 1) % panels.length; break;
        case "ArrowLeft": next = (i + panels.length - 1) % panels.length; break;
        default: return;
      }
      event.preventDefault();
      select(next);
      tabs.children[next].focus();
    });
    tabs.append(button);
  });
  panels[0].before(tabs);
  select(0);
}
