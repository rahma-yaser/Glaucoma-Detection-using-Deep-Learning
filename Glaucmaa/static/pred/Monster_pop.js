let im_title = document.querySelector(".IUI");
let buta = document.querySelector(".prin");
let voli = document.querySelector(".temp");
let pop = document.querySelector(".PopUp");
let fill = document.querySelector(".fil");
let res = document.getElementById("Res");
let show = document.getElementById("SR");
let es = document.getElementById("Esc");
let pait = document.getElementById("PN");
let age = document.getElementById("PA");


im_title.addEventListener("change", () => {
  voli.classList.remove("temp");
});

buta.addEventListener("click", () => {
  window.print();
});





document.forms[0].onsubmit = function (e) {
  let Agevalid = false;
  let Uservalid = false;

  if (pait.value !== "" ) {
    Uservalid = true;
  }

  if (age.value !== "" && age.value < 99) {
    Agevalid = true;
  } else {
    Agevalid = false;
  }

  if (Agevalid === false || Uservalid === false) {
    e.preventDefault();
  }
};


show.addEventListener("click", () => {
  pop.classList.remove("Popnone");
  pop.classList.add("Popdisplay");
  fill.classList.remove("fillnone");
  fill.classList.add("filldisplay");
}) 

es.addEventListener("click", ()=>{
    pop.classList.remove("Popdisplay");
    pop.classList.add("Popnone");
    fill.classList.remove("filldisplay");
    fill.classList.add("fillnone")
}) ;

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    pop.classList.remove("Popdisplay");
    pop.classList.add("Popnone");
    fill.classList.remove("filldisplay");
    fill.classList.add("fillnone");
  }
});