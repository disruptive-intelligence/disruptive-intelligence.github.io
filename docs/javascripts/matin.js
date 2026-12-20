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
  const ratings = Array.from(document.querySelectorAll(".kw-rating"));
  const key = "di-revision-jour-v2";
  let choices = {};
  try {
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved && saved.day === session.dataset.day && saved.choices) choices = saved.choices;
  } catch {}
  function update() {
    let count = 0;
    const review = [];
    ratings.forEach((row, i) => {
      row.hidden = false;
      if (choices[i] !== undefined) count++;
      if (choices[i] === 1) review.push(row.closest("section").querySelector("h2").textContent.slice(5));
      row.querySelectorAll("button").forEach((b, j) => b.setAttribute("aria-pressed", String(choices[i] === j)));
    });
    session.querySelector("progress").value = count;
    session.querySelector("span").textContent = count + " sur " + ratings.length +
      (count === ratings.length ? " · Séance terminée" : "") + (review.length ? " · À revoir — " + review.join(", ") : "");
  }
  ratings.forEach((row, i) => row.querySelectorAll("button").forEach((b, j) => {
    b.addEventListener("click", () => {
      if (choices[i] === j) delete choices[i];
      else choices[i] = j;
      try { localStorage.setItem(key, JSON.stringify({day: session.dataset.day, choices})); } catch {}
      update();
    });
  }));
  update();
})();
