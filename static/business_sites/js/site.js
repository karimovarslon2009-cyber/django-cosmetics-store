(() => {
  const select = document.querySelector("[data-skin]");
  if (!select) return;
  const plan = {
    dry: { name: "Quruq", wash: "Yumshoq yuvish geli, iliq suv bilan.", cream: "Seramidli namlovchi krem, qalinroq qatlam.", serum: "Zardobni o‘tkazib yuboring yoki namlovchi zardob tanlang." },
    oily: { name: "Yog‘li", wash: "Yumshoq yuvish geli, ikki marta.", cream: "Namlovchi kremning yupqa qatlami.", serum: "Niatsinamidli zardob, 2–3 tomchi." },
    combo: { name: "Aralash", wash: "Yumshoq yuvish geli.", cream: "Namlovchi krem: yonoqlarga ko‘proq, peshonaga kamroq.", serum: "Niatsinamidli zardob faqat yog‘lanadigan joylarga." },
    sens: { name: "Sezgir", wash: "Yumshoq yuvish geli, faqat kechqurun; ertalab oddiy suv.", cream: "Namlovchi krem, avval quloq orqasida sinab ko‘ring.", serum: "Yangi zardobni haftada 2 martadan boshlang." },
  };
  const link = document.querySelector("[data-skin-link]");
  const update = () => {
    const skin = plan[select.value];
    document.querySelectorAll("[data-for]").forEach((cell) => { cell.textContent = skin[cell.dataset.for]; });
    link.href = `${link.pathname}?skin_type=${encodeURIComponent(skin.name)}&topic=Parvarish+tartibi`;
  };
  select.addEventListener("change", update);
  update();
})();
