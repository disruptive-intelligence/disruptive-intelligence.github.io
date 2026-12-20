/* Le lecteur natif et les corrections restent utilisables sans JavaScript. */
(() => {
  document.querySelectorAll(".kw-audio").forEach(group => {
    const players = group.querySelectorAll("audio");
    players.forEach(player => {
      player.addEventListener("play", () => {
        players.forEach(other => { if (other !== player) other.pause(); });
      });
      const chapters = player.parentElement.querySelector(".kw-chapters");
      if (!chapters) return;
      chapters.hidden = false;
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
  });
  const session = document.querySelector(".kw-study");
  if (!session) return;
  const ratings = Array.from(document.querySelectorAll(".kw-rating"));
  const key = "di-revision-jour";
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
    session.querySelector("span").textContent = count + " sur 3" +
      (count === 3 ? " · Séance terminée" : "") + (review.length ? " · À revoir — " + review.join(", ") : "");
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
