// mailto: links do nothing when no mail program is set up (common with webmail).
// Clicking one opens a small dialog: copy the address, or compose in Gmail, Outlook or the mail app.
(() => {
  const de = document.documentElement.lang === "de";
  const L = de
    ? { title: "E-Mail schreiben", subject: "Betreff", copy: "Adresse kopieren", copied: "Kopiert", app: "Mail-Programm", close: "Schließen" }
    : { title: "Write me an email", subject: "Subject", copy: "Copy address", copied: "Copied", app: "Mail app", close: "Close" };

  const dlg = document.createElement("dialog");
  dlg.className = "mail-dialog";
  dlg.innerHTML = `
    <form method="dialog" class="mail-close"><button aria-label="${L.close}">×</button></form>
    <h3>${L.title}</h3>
    <p class="mail-addr"></p>
    <p class="small mail-subj"></p>
    <div class="mail-actions">
      <button type="button" class="btn btn-primary mail-copy">${L.copy}</button>
      <a class="btn btn-ghost mail-gmail" target="_blank" rel="noopener">Gmail</a>
      <a class="btn btn-ghost mail-outlook" target="_blank" rel="noopener">Outlook</a>
      <a class="btn btn-ghost mail-app">${L.app}</a>
    </div>`;
  document.body.appendChild(dlg);
  dlg.addEventListener("click", (e) => { if (e.target === dlg) dlg.close(); });

  const copyBtn = dlg.querySelector(".mail-copy");
  let current = "";
  copyBtn.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(current);
      copyBtn.textContent = L.copied;
    } catch {
      getSelection().selectAllChildren(dlg.querySelector(".mail-addr"));
    }
    setTimeout(() => (copyBtn.textContent = L.copy), 1600);
  });

  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="mailto:"]');
    if (!a || a.closest(".mail-dialog") || typeof dlg.showModal !== "function") return;
    e.preventDefault();
    const url = new URL(a.href);
    const to = decodeURIComponent(url.pathname);
    const subject = url.searchParams.get("subject") || "";
    current = to;
    const q = encodeURIComponent;
    dlg.querySelector(".mail-addr").textContent = to;
    dlg.querySelector(".mail-subj").textContent = subject ? `${L.subject}: ${subject}` : "";
    dlg.querySelector(".mail-gmail").href = `https://mail.google.com/mail/?view=cm&fs=1&to=${q(to)}&su=${q(subject)}`;
    dlg.querySelector(".mail-outlook").href = `https://outlook.office.com/mail/deeplink/compose?to=${q(to)}&subject=${q(subject)}`;
    dlg.querySelector(".mail-app").href = a.href;
    dlg.showModal();
  });
})();
