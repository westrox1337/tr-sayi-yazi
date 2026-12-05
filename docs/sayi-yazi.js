// tr_sayi_yazi'nin JavaScript karşılığı (tarayıcı ve Node). Python sürümüyle aynı sonucu verir.
(function (kok) {
  "use strict";
  const BIRLER = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"];
  const ONLAR = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"];
  const OLCEKLER = ["", "bin", "milyon", "milyar", "trilyon", "katrilyon", "kentilyon"];

  function ucBasamak(n) {
    const yuz = Math.floor(n / 100), on = Math.floor((n % 100) / 10), bir = n % 10, k = [];
    if (yuz) { if (yuz > 1) k.push(BIRLER[yuz]); k.push("yüz"); }
    if (on) k.push(ONLAR[on]);
    if (bir) k.push(BIRLER[bir]);
    return k;
  }

  function tamSayi(n) { // n: BigInt >= 0
    if (n === 0n) return ["sıfır"];
    const gruplar = [];
    while (n > 0n) { gruplar.push(Number(n % 1000n)); n /= 1000n; }
    if (gruplar.length > OLCEKLER.length) throw new Error("Sayı çok büyük (en fazla kentilyon basamağı desteklenir).");
    let k = [];
    for (let i = gruplar.length - 1; i >= 0; i--) {
      const g = gruplar[i];
      if (!g) continue;
      if (i === 1 && g === 1) { k.push("bin"); continue; }
      k = k.concat(ucBasamak(g));
      if (OLCEKLER[i]) k.push(OLCEKLER[i]);
    }
    return k;
  }

  // "1.234,50" / "1.000.000" / "1234.5" -> {eksi, tam: "1234", kesir: "50"}
  function ayristir(girdi) {
    let s = String(girdi).trim().replace(/\s/g, "");
    if (s.includes(",") || /^-?\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, "").replace(",", ".");
    const m = /^([+-]?)(\d*)(?:\.(\d*))?$/.exec(s);
    if (!m || (m[2] === "" && !m[3])) throw new Error("Sayı değil: " + girdi);
    return { eksi: m[1] === "-", tam: m[2] || "0", kesir: m[3] || "" };
  }

  function birlestir(k, bitisik) { return k.join(bitisik ? "" : " "); }

  function yaziya(girdi, bitisik) {
    const s = ayristir(girdi);
    if (/[1-9]/.test(s.kesir)) throw new Error("Tam sayı girin; kesirli tutar için tutar modunu kullanın.");
    const n = BigInt(s.tam);
    return birlestir((s.eksi && n > 0n ? ["eksi"] : []).concat(tamSayi(n)), bitisik);
  }

  function tutarYaziya(girdi, bitisik, birim, altBirim) {
    birim = birim || "lira"; altBirim = altBirim || "kuruş";
    const s = ayristir(girdi);
    let kurus = BigInt(s.tam) * 100n + BigInt((s.kesir + "00").slice(0, 2));
    if ((s.kesir[2] || "0") >= "5") kurus += 1n; // yarım yukarı yuvarlama (Python: ROUND_HALF_UP)
    const ana = kurus / 100n, alt = kurus % 100n;
    let k = s.eksi && kurus > 0n ? ["eksi"] : [];
    if (ana || !alt) k = k.concat(tamSayi(ana), [birim]);
    if (alt) k = k.concat(tamSayi(alt), [altBirim]);
    return birlestir(k, bitisik);
  }

  const api = { yaziya, tutarYaziya };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else kok.SayiYazi = api;
})(this);
