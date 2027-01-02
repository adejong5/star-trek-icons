// The page already lists every icon. This shows one at a time, named in the
// address after the #, so links and the back button work.
(() => {
  const REPO = "https://github.com/adejong5/star-trek-icons";
  const START = "klingon-bird-of-prey";
  const AROUND = 6;
  const SECONDS = 5;
  const $ = (id) => document.getElementById(id);

  const icons = [...document.querySelectorAll(".tile")].map((tile) => ({
    tile,
    name: tile.hash.slice(1),
    title: tile.textContent.trim(),
    svg: tile.querySelector("svg"),
  }));
  const methods = [...document.querySelectorAll("[data-prefix]")];
  const filters = [...document.querySelectorAll("[data-filter]")];
  let at = Math.max(0, icons.findIndex((icon) => icon.name === START));
  let method = methods[0];
  let group = "";
  let timer;
  let slideshow;

  const near = (offset) => icons[(((at + offset) % icons.length) + icons.length) % icons.length];

  const resetCopy = () => {
    clearTimeout(timer);
    $("copy").textContent = "Copy name";
  };

  function drawName() {
    const { name, tile } = icons[at];
    const spook = method.dataset.guide === "spook";
    $("code").textContent = method.dataset.prefix + name;
    $("guide").textContent = `${method.textContent} install guide`;
    $("guide").href = `${REPO}#${method.dataset.guide}`;
    $("warning").hidden = !(spook && "noSpook" in tile.dataset);
    for (const button of methods) button.setAttribute("aria-pressed", button === method);
    resetCopy();
  }

  function draw() {
    const { name, title, tile, svg } = icons[at];
    document.documentElement.style.setProperty("--glow", tile.dataset.glow);
    document.title = `${title} | Star Trek Icons`;
    $("title").textContent = title;
    $("by").textContent = `${tile.dataset.group}. ${tile.dataset.by}.`;
    $("file").href = `${REPO}/blob/main/StarTrek/${name}.svg`;
    $("close").href = `#${name}`;
    $("current").replaceChildren(svg.cloneNode(true));
    for (const button of document.querySelectorAll(".ghost")) {
      button.replaceChildren(near(Number(button.dataset.step)).svg.cloneNode(true));
    }
    $("near").replaceChildren(
      ...Array.from({ length: AROUND * 2 + 1 }, (_, i) => {
        const icon = near(i - AROUND);
        const button = document.createElement("button");
        button.type = "button";
        button.title = icon.title;
        button.dataset.far = Math.abs(i - AROUND);
        button.setAttribute("aria-label", icon.title);
        button.setAttribute("aria-pressed", i === AROUND);
        button.append(icon.svg.cloneNode(true));
        button.addEventListener("click", () => {
          step(i - AROUND);
          $("near").children[AROUND].focus();
        });
        return button;
      }),
    );
    for (const icon of icons) icon.tile.removeAttribute("aria-current");
    tile.setAttribute("aria-current", "true");
    drawName();
  }

  function play() {
    clearInterval(slideshow);
    slideshow = setInterval(() => {
      // Wait while someone is about to use the icon on screen.
      const busy = ".details:hover, .near:hover, .ghost:hover, #single :focus-visible:not(#play)";
      if (document.hidden || document.querySelector(busy)) return;
      at = icons.indexOf(near(1));
      draw();
    }, SECONDS * 1000);
    drawPlay();
  }

  function pause() {
    clearInterval(slideshow);
    slideshow = undefined;
    drawPlay();
  }

  function drawPlay() {
    const label = slideshow ? "Pause slideshow" : "Play slideshow";
    $("play").classList.toggle("playing", Boolean(slideshow));
    $("play").setAttribute("aria-label", label);
    $("play").title = label;
  }

  // Stepping replaces the address, so going back does not replay every icon.
  function step(by) {
    pause();
    at = icons.indexOf(near(by));
    history.replaceState(null, "", `#${icons[at].name}`);
    draw();
    $("status").textContent = icons[at].title;
  }

  function filter() {
    const query = $("search").value.trim().toLowerCase();
    let shown = 0;
    for (const { tile, name, title } of icons) {
      const text = `${name} ${title} ${tile.dataset.group}`.toLowerCase();
      const match = (!group || tile.dataset.group === group) && text.includes(query);
      tile.parentElement.hidden = !match;
      shown += match;
    }
    $("none").textContent = shown ? "" : "No icon matches that search.";
    for (const button of filters) button.setAttribute("aria-pressed", button.dataset.filter === group);
  }

  function follow(moved) {
    const name = location.hash.slice(1);
    const all = name === "all";
    document.body.classList.toggle("all-icons", all);
    pause();
    const found = icons.findIndex((icon) => icon.name === name);
    if (found >= 0) at = found;
    draw();
    if (all) {
      document.title = "All icons | Star Trek Icons";
      group = "";
      $("search").value = "";
      filter();
    }
    if (moved) {
      scrollTo(0, 0);
      $(all ? "grid-title" : "title").focus({ preventScroll: true });
    }
  }

  async function copy() {
    pause();
    const text = $("code").textContent;
    let copied = true;
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      // Blocked, or not a secure page: select the name, which the old way copies.
      getSelection().selectAllChildren($("code"));
      copied = document.execCommand("copy");
      if (copied) getSelection().removeAllRanges();
    }
    clearTimeout(timer);
    $("copy").textContent = copied ? "Copied" : "Name selected";
    $("status").textContent = copied ? `Copied ${text}` : "Could not copy. The name is selected.";
    timer = setTimeout(resetCopy, 2500);
  }

  for (const button of document.querySelectorAll("[data-step]")) {
    button.addEventListener("click", () => step(Number(button.dataset.step)));
  }
  for (const button of methods) {
    button.addEventListener("click", () => {
      pause();
      method = button;
      drawName();
    });
  }
  for (const button of filters) {
    button.addEventListener("click", () => {
      group = button.dataset.filter;
      filter();
    });
  }
  $("search").addEventListener("input", filter);
  $("copy").addEventListener("click", copy);
  $("play").addEventListener("click", () => {
    if (slideshow) {
      pause();
    } else {
      step(1);
      play();
    }
  });
  addEventListener("hashchange", () => follow(true));
  addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    const all = document.body.classList.contains("all-icons");
    if (all && event.key === "Escape") $("close").click();
    if (!all && event.key === "ArrowLeft") step(-1);
    if (!all && event.key === "ArrowRight") step(1);
  });

  // Swipe sideways on the large icon.
  const stage = document.querySelector(".stage");
  let touch;
  stage.addEventListener("touchstart", (event) => {
    touch = event.touches.length === 1 ? event.touches[0] : undefined;
  }, { passive: true });
  stage.addEventListener("touchend", (event) => {
    if (!touch) return;
    const end = event.changedTouches[0];
    const x = end.clientX - touch.clientX;
    if (Math.abs(x) > 50 && Math.abs(x) > 2 * Math.abs(end.clientY - touch.clientY)) step(x < 0 ? 1 : -1);
    touch = undefined;
  }, { passive: true });

  follow(false);
  // A link to one icon stays on it, and so does a browser set to less motion.
  if (!location.hash && !matchMedia("(prefers-reduced-motion: reduce)").matches) play();
})();
