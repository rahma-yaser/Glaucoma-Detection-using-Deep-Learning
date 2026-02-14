let pss = document.querySelector("[type='password']");
let mail = document.querySelector("[type='email']");
let EmForm = document.querySelector(".Formem");
let PasForm = document.querySelector(".Formpas");
let pattern = /^[\w-\.]+@([\w-]+\.)+[\w-]{2,4}$/;

document.forms[0].onsubmit = function (e) {
  let Passvalid = false;
  let Emailvalid = false;

  if (mail.value.match(pattern)) {
    Emailvalid = true;
    EmForm.classList.remove("em");
  } else {
    Emailvalid = false;
    EmForm.classList.add("em");
  }

  if (pss.value !== "" && pss.value.length >= 8) {
    Passvalid = true;
    PasForm.classList.remove("pas");
  } else {
    Passvalid = false;
    PasForm.classList.add("pas");
  }

  if (Passvalid === false || Emailvalid === false) {
    e.preventDefault();
  }
};
