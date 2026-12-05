// Sprawdza kanał YouTube NA ŻYWO (nie przez Metricool): lista Shorts z wyświetleniami i duplikaty tytułów.
// Użycie: node tools/yt-audit.js <ID_KANAŁU UC...>   Kod 1 = są duplikaty.
const id = process.argv[2];
if (!/^UC[\w-]{22}$/.test(id || "")) { console.error("podaj ID kanału (UC...)"); process.exit(2); }
(async () => {
  const r = await fetch(`https://www.youtube.com/channel/${id}/shorts`, { headers: { "user-agent": "Mozilla/5.0", "accept-language": "en" } });
  const h = await r.text();
  const re = /"accessibilityText":"([^"]*?), ([^,"]*?) - play Short"/g;
  const rows = []; let m;
  while ((m = re.exec(h))) rows.push({ title: m[1], views: m[2] });
  if (!rows.length) { console.error("brak danych (zmiana układu strony?)"); process.exit(2); }
  const seen = {}; let dup = 0;
  for (const x of rows) { seen[x.title] = (seen[x.title] || 0) + 1; }
  for (const x of rows) console.log((seen[x.title] > 1 ? "DUPLIKAT " : "") + x.views + " | " + x.title);
  for (const t in seen) if (seen[t] > 1) dup++;
  console.log(`Shorts: ${rows.length}, duplikaty tytułów: ${dup}`);
  process.exit(dup ? 1 : 0);
})();
