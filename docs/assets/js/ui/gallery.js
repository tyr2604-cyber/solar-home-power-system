/** Photo lightbox on <dialog>; the photo grows from its tile with a view transition where supported. */
export function initGallery() {
  const dialog = document.getElementById("lightbox");
  const big = dialog.querySelector("img");
  let tile = null;

  const morph = async (from, to, change) => {
    const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!document.startViewTransition || calm) return change();
    from.style.viewTransitionName = "photo";
    const transition = document.startViewTransition(() => { from.style.viewTransitionName = ""; change(); to.style.viewTransitionName = "photo"; });
    await transition.finished.catch(() => {});
    to.style.viewTransitionName = "";
  };

  for (const button of document.querySelectorAll(".photo button")) {
    button.addEventListener("click", async () => {
      tile = button.querySelector("img");
      big.width = button.dataset.w; big.height = button.dataset.h;
      big.src = button.dataset.full; big.alt = tile.alt;
      dialog.querySelector("p").textContent = button.querySelector("span strong").textContent;
      await big.decode().catch(() => { big.src = tile.currentSrc; });
      morph(tile, big, () => dialog.showModal());
    });
  }
  const close = () => morph(big, tile, () => dialog.close());
  dialog.querySelector("button").addEventListener("click", close);
  dialog.addEventListener("click", (e) => { if (e.target === dialog) close(); });
  dialog.addEventListener("cancel", (e) => { e.preventDefault(); close(); });
}
