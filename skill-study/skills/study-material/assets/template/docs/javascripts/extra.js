// 画像をクリックすると、画面いっぱいに拡大して表示する。もう一度クリックするか、Esc キーで閉じる。
document.addEventListener("DOMContentLoaded", () => {
  const overlay = document.createElement("div");
  overlay.className = "zoom-overlay";
  overlay.hidden = true;
  const zoomed = document.createElement("img");
  overlay.appendChild(zoomed);
  document.body.appendChild(overlay);

  const close = () => { overlay.hidden = true; };
  overlay.addEventListener("click", close);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });

  document.querySelectorAll(".md-typeset img").forEach((img) => {
    if (img.closest("a")) return;
    img.classList.add("zoomable");
    img.addEventListener("click", () => {
      zoomed.src = img.currentSrc || img.src;
      zoomed.alt = img.alt;
      overlay.hidden = false;
    });
  });
});
