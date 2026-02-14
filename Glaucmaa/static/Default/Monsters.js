let im_title = document.querySelector(".IUI");
let buta = document.querySelector(".prin");
let voli = document.querySelector(".temp");
im_title.addEventListener("change", () => {
  voli.classList.remove("temp");
});

buta.addEventListener("click", () => {
  window.print();
});
