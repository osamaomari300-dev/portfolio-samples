// Menu data: each item has English and Arabic names plus a price.
const menuItems = [
  { en: "Turkish Coffee", ar: "قهوة تركية", price: "2.00" },
  { en: "Espresso",       ar: "إسبريسو",    price: "2.50" },
  { en: "Iced Latte",     ar: "لاتيه مثلج", price: "3.50" },
  { en: "Baklava",        ar: "بقلاوة",     price: "3.00" },
  { en: "Knafeh",         ar: "كنافة",      price: "4.00" },
  { en: "Mint Tea",       ar: "شاي بالنعنع", price: "1.50" },
];

let lang = "en";

function renderMenu() {
  const grid = document.getElementById("menu-grid");
  grid.innerHTML = menuItems.map(item => `
    <div class="card">
      <h3>${item[lang]}</h3>
      <p class="price">$${item.price}</p>
    </div>
  `).join("");
}

function toggleLang() {
  lang = lang === "en" ? "ar" : "en";
  const html = document.documentElement;
  html.lang = lang;
  html.dir = lang === "ar" ? "rtl" : "ltr";

  document.querySelectorAll("[data-en]").forEach(el => {
    el.textContent = el.dataset[lang];
  });
  document.getElementById("lang-toggle").textContent =
    lang === "en" ? "العربية" : "English";

  renderMenu();
}

renderMenu();
