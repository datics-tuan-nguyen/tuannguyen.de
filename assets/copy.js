document.querySelectorAll("button.copy").forEach((btn) => {
  const label = btn.textContent;
  btn.addEventListener("click", async () => {
    const text = document.getElementById(btn.dataset.copy)?.innerText ?? "";
    try {
      await navigator.clipboard.writeText(text);
      btn.textContent = document.documentElement.lang === "de" ? "Kopiert" : "Copied";
    } catch {
      btn.textContent = "–";
    }
    setTimeout(() => (btn.textContent = label), 1600);
  });
});
