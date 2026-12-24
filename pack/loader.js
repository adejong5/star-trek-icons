(() => {
  const PREFIX = "star-trek";
  const ICONS = {/* ICONS */};

  window.customIcons = window.customIcons || {};
  window.customIcons[PREFIX] = {
    getIcon: async (name) => (Object.hasOwn(ICONS, name) ? ICONS[name] : { path: "" }),
    getIconList: async () =>
      Object.keys(ICONS).map((name) => ({ name, keywords: ["star trek"] })),
  };

  // Home Assistant draws the sidebar and dashboard tabs before this file loads.
  // Icons it could not find then stay blank, so ask those to load again.
  const reload = (root) => {
    for (const el of root.querySelectorAll("*")) {
      if (el.localName === "ha-icon" && el._legacy && el.icon?.startsWith(`${PREFIX}:`)) {
        el._legacy = false;
        el._loadIcon?.();
      }
      if (el.shadowRoot) reload(el.shadowRoot);
    }
  };
  reload(document);
  setTimeout(() => reload(document), 250);
  setTimeout(() => reload(document), 1500);
})();
