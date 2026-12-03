// DIMO site settings. Paste Dom's QuickBooks payment links between the quotes.
// While a link is empty, its button says "Payment link coming soon".
window.DIMO = {
  depositLink: "",   // QuickBooks payment link for the $100 deposit
  balanceLink: "",   // QuickBooks payment link for the $1,550 balance (due Feb 15, 2027)
  registerForm: "https://docs.google.com/forms/d/e/1FAIpQLSf2MTQWtUdmgKgc-b7jq-o-BIzydDI-xrzaAdSqLYW2jQ1zug/viewform",
  contact: ""        // e.g. "Dom Fiocco, (407) 555-0000, dom@example.com"
};
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll("[data-pay]").forEach(function (a) {
    var url = window.DIMO[a.dataset.pay + "Link"];
    if (url) { a.href = url; a.target = "_blank"; a.rel = "noopener"; }
    else { a.removeAttribute("href"); a.classList.add("soon"); a.textContent += " (payment link coming soon)"; }
  });
  document.querySelectorAll("[data-contact]").forEach(function (el) {
    if (window.DIMO.contact) el.textContent = "Questions? " + window.DIMO.contact;
  });
});
