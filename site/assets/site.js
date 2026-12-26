// Controller Today: forms are not connected yet, so every form says nothing was sent.
{
  const words = {
    signup: "Nothing was sent. Sign-up isn't connected yet.",
    contact: "Nothing was sent. This form isn't connected yet, so please email contactus@controllertoday.com instead.",
    kit: "Nothing was sent. This form isn't connected yet, so please email contactus@controllertoday.com instead."
  };
  for (const f of document.querySelectorAll("form[data-form]")) {
    f.addEventListener("submit", ev => {
      ev.preventDefault();
      const m = f.querySelector(".msg");
      if (m) { m.textContent = words[f.dataset.form] || words.contact; m.classList.add("on"); }
    });
  }

  // Phone menu
  const nav = document.querySelector(".nav");
  const btn = document.querySelector(".menubtn");
  if (nav && btn) {
    btn.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // Search button opens the search box
  const sbtn = document.querySelector(".searchbtn");
  if (nav && sbtn) {
    sbtn.addEventListener("click", () => {
      const on = nav.classList.toggle("searching");
      sbtn.setAttribute("aria-expanded", on ? "true" : "false");
      if (on) { const i = document.getElementById("q"); if (i) i.focus(); }
    });
    document.addEventListener("keydown", ev => {
      if (ev.key === "Escape" && nav.classList.contains("searching")) {
        nav.classList.remove("searching"); sbtn.setAttribute("aria-expanded", "false"); sbtn.focus();
      }
    });
  }

  // Story search over the site's own list of stories
  const q = document.getElementById("q");
  const box = document.querySelector(".search .results");
  const all = window.CT_STORIES || [];
  const esc = t => String(t).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));
  if (q && box) {
    const show = () => {
      const v = q.value.trim().toLowerCase();
      if (!v) { box.hidden = true; box.innerHTML = ""; return; }
      const hits = all.filter(s => (s.t + " " + s.k).toLowerCase().includes(v)).slice(0, 6);
      box.innerHTML = hits.length
        ? hits.map(s => `<a href="${esc(s.u)}"><span>${esc(s.k)} · ${esc(s.d)}</span>${esc(s.t)}</a>`).join("")
        : "<p>No stories match. Try another word, such as audit, close or ERP.</p>";
      box.hidden = false;
    };
    q.addEventListener("input", show);
    q.addEventListener("keydown", ev => { if (ev.key === "Escape") { q.value = ""; show(); } });
    document.addEventListener("click", ev => { if (!ev.target.closest(".search")) box.hidden = true; });
  }
}
