/* Le lecteur natif et les corrections restent utilisables sans JavaScript. */
(() => {
  document.querySelectorAll(".kw-audio").forEach(group => {
    const player = group.querySelector("audio");
    const picker = group.querySelector("select");
    const download = group.querySelector("a[download]");
    const chapters = group.querySelector(".kw-chapters");
    const positions = new Map();
    function showChapters() {
      if (chapters) chapters.hidden = !player.src.endsWith("-long.mp3");
    }
    showChapters();
    if (picker) {
      picker.selectedIndex = 0;
      picker.addEventListener("change", () => {
        const playing = !player.paused;
        const rate = player.playbackRate;
        positions.set(player.src, player.ended ? 0 : player.currentTime);
        player.src = download.href = picker.value;
        player.setAttribute("aria-label", picker.selectedOptions[0].textContent);
        player.playbackRate = rate;
        player.currentTime = positions.get(player.src) || 0;
        showChapters();
        if (playing) player.play().catch(() => player.focus());
      });
    }
    if (!chapters) return;
    const buttons = Array.from(chapters.querySelectorAll("button"));
    buttons.forEach(button => button.addEventListener("click", () => {
      player.currentTime = Number(button.dataset.seek);
      player.play().catch(() => player.focus());
    }));
    player.addEventListener("timeupdate", () => {
      buttons.forEach((button, i) => button.setAttribute("aria-current",
        String(player.currentTime >= Number(button.dataset.seek) &&
        (!buttons[i + 1] || player.currentTime < Number(buttons[i + 1].dataset.seek)))));
    });
  });
  const session = document.querySelector(".kw-study");
  if (!session) return;
  const { cards, plan } = JSON.parse(session.dataset.study);
  const key = "di-revision-v3";
  const day = session.dataset.day;
  const intervals = [14, 5, 1];
  function dueDate(choice) {
    const d = new Date(day + "T00:00:00Z");
    d.setUTCDate(d.getUTCDate() + intervals[choice]);
    return d.toISOString().slice(0, 10);
  }
  let history = {};
  let saved;
  try {
    saved = JSON.parse(localStorage.getItem(key));
    if (saved && saved.history && typeof saved.history === "object") history = saved.history;
  } catch {}
  const record = i => history[cards[i].title];
  function rank(i) {
    const r = record(i);
    if (!r) return "1";
    return (r.due <= day ? "0" : "2") + r.due;
  }
  function prioritize(indices) {
    return [...indices].sort((a, b) => rank(a).localeCompare(rank(b)));
  }
  // Figer la séance du jour, même après une note ou une nouvelle publication.
  const byName = new Map(cards.map((card, i) => [card.title, i]));
  let ids = saved?.day === day && Array.isArray(saved.names)
    ? saved.names.map(name => byName.get(name)) : [];
  if (ids.length !== 6 || new Set(ids).size !== 6 || ids.includes(undefined)) {
    ids = prioritize(plan.focus).slice(0, 4);
    ids.push(...prioritize(plan.pool).slice(0, 6 - ids.length));
  }
  const names = ids.map(i => cards[i].title);
  const before = saved?.day === day ? (saved.before || {}) :
    Object.fromEntries(ids.filter(i => record(i)).map(i => [cards[i].title, record(i)]));
  const rows = [...document.querySelectorAll(".kw-drill")];
  const status = session.querySelector("span");
  function save() {
    try {
      localStorage.setItem(key, JSON.stringify({day, history, names, before}));
    } catch {
      document.querySelector(".kw-intervals").textContent = "Stockage indisponible. Le bilan reste sur cette page.";
    }
  }
  function update() {
    let count = 0;
    rows.forEach((row, i) => {
      const current = record(ids[i]);
      const rated = current?.day === day;
      if (rated) count++;
      row.querySelectorAll("button").forEach((b, j) =>
        b.setAttribute("aria-pressed", String(rated && current.choice === j)));
      row.querySelector(".kw-rating small").textContent = rated
        ? "Échéance le " + current.due.split("-").reverse().join("/")
        : current?.due <= day ? "Rappel arrivé à échéance" : "";
    });
    session.querySelector("progress").value = count;
    status.textContent = count + " sur 6" + (count === 6 ? " · Séance terminée" : "");
  }
  rows.forEach((row, i) => {
    const card = cards[ids[i]];
    row.querySelector("h2").textContent = "0" + (i + 1) + " · " + card.title;
    row.querySelector("p").textContent = card.prompt;
    const [oral, detailed] = row.querySelectorAll("details");
    oral.querySelector("p").textContent = card.oral;
    const paragraphs = detailed.querySelectorAll("p");
    paragraphs[0].textContent = card.explanation;
    paragraphs[1].textContent = card.detail;
    paragraphs[2].querySelector("span").textContent = card.example;
    detailed.querySelector("a").href = card.link;
    row.querySelector(".kw-rating").hidden = false;
    row.querySelectorAll("button").forEach((b, choice) => {
      b.addEventListener("click", () => {
        const previous = history[card.title];
        if (previous?.day === day && previous.choice === choice) {
          if (before[card.title]) history[card.title] = before[card.title];
          else delete history[card.title];
        } else {
          history[card.title] = { day, choice, due: dueDate(choice) };
        }
        save();
        update();
      });
    });
  });
  save();
  update();
})();
