"use strict";
(() => {
  let opener = null, activeDialog = null;
  if (typeof HTMLDialogElement !== "undefined" && typeof HTMLDialogElement.prototype.showModal === "function") {
    for (const link of document.querySelectorAll("a[data-dialog]")) {
      const dialog = document.getElementById(link.dataset.dialog);
      if (!(dialog instanceof HTMLDialogElement)) continue;
      link.setAttribute("aria-haspopup", "dialog");
      link.setAttribute("aria-controls", dialog.id);
      link.addEventListener("click", event => {
        if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0) return;
        event.preventDefault();
        if (activeDialog?.open) return;
        opener = link;
        activeDialog = dialog;
        dialog.showModal();
        document.body.classList.add("dialog-open");
      });
    }
    for (const dialog of document.querySelectorAll("dialog")) {
      dialog.addEventListener("click", event => {
        if (event.target !== dialog) return;
        const b = dialog.getBoundingClientRect();
        if (event.clientX < b.left || event.clientX > b.right || event.clientY < b.top || event.clientY > b.bottom) dialog.close();
      });
      dialog.addEventListener("close", () => {
        if (activeDialog !== dialog) return;
        document.body.classList.remove("dialog-open");
        activeDialog = null;
        const previous = opener;
        opener = null;
        if (previous?.isConnected) previous.focus({preventScroll:true});
      });
    }
  }
  const nav = [...document.querySelectorAll(".navigation a")];
  const sections = nav.map(a => document.getElementById(a.hash.slice(1))).filter(Boolean);
  function activeSection() {
    const threshold = (document.querySelector(".site-header")?.offsetHeight || 64) + 35;
    let current = sections[0];
    for (const section of sections) if (section.getBoundingClientRect().top <= threshold) current = section;
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 3 && window.scrollY > 0) current = sections.at(-1);
    for (const a of nav) {
      if (current && a.hash === "#" + current.id) a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
    }
  }
  let pending = false;
  function scheduleNav() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(() => { pending = false; activeSection(); });
  }
  addEventListener("scroll", scheduleNav, {passive:true});
  addEventListener("resize", scheduleNav);
  activeSection();
})();