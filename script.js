// SALUS website · small helpers only (no libraries, loads instantly)
(function () {
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // header turns to frosted glass once you scroll
  const bar = document.getElementById("top-bar");
  const onScroll = () => bar && bar.classList.toggle("scrolled", window.scrollY > 40);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // mobile menu
  const menuBtn = document.getElementById("menuBtn");
  const menu = document.getElementById("menu");
  if (menuBtn && menu) {
    menuBtn.addEventListener("click", () => {
      const open = menu.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.textContent = open ? "✕" : "☰";
    });
    menu.querySelectorAll("a").forEach((a) =>
      a.addEventListener("click", () => {
        menu.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
        menuBtn.textContent = "☰";
      })
    );
  }

  // sections rise in as they scroll into view; the garden plants pop up one by one
  const io = new IntersectionObserver(
    (entries) => entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }),
    { threshold: 0.15 }
  );
  document.querySelectorAll(".reveal, #field").forEach((el) => io.observe(el));

  // the Plan demo types a sentence, then the parts it understood appear
  const typed = document.getElementById("typed");
  const chips = document.querySelectorAll("#chips .chip");
  const line = "Remind me to call Amma at 6 pm every Wednesday";
  function play() {
    if (!typed) return;
    if (reduce) { typed.textContent = line; chips.forEach((c) => c.classList.add("on")); return; }
    typed.textContent = "";
    chips.forEach((c) => c.classList.remove("on"));
    let i = 0;
    const t = setInterval(() => {
      typed.textContent = line.slice(0, ++i);
      if (i >= line.length) {
        clearInterval(t);
        chips.forEach((c, k) => setTimeout(() => c.classList.add("on"), 250 + k * 220));
        setTimeout(play, 6500);
      }
    }, 55);
  }
  const demo = document.querySelector(".demo");
  if (demo) {
    const io2 = new IntersectionObserver((es) => { if (es[0].isIntersecting) { play(); io2.disconnect(); } }, { threshold: 0.4 });
    io2.observe(demo);
  }

  // copy email
  const copyBtn = document.getElementById("copyBtn");
  const emailText = document.getElementById("emailText");
  const copied = document.getElementById("copied");
  if (copyBtn && emailText) {
    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(emailText.textContent.trim());
        copied.textContent = "Copied!";
      } catch (e) {
        const r = document.createRange();
        r.selectNodeContents(emailText);
        const s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
        copied.textContent = "Selected. Press Ctrl+C to copy.";
      }
      setTimeout(() => (copied.textContent = ""), 2500);
    });
  }

  const y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
