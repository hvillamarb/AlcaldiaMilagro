/*
 * ADAPTADOR: convierte el JSON de la fuente al formato que usa el tablero.
 * Es el ÚNICO archivo que tienes que tocar cuando veas la estructura real
 * del JSON (DevTools → Network → Response).
 *
 * Formato que espera el tablero:
 * {
 *   actualizado: "2026-11-29T18:25:00",        // hora del corte (opcional)
 *   dignidades: [
 *     { tipo: "alcaldia",                        // "alcaldia" | "prefectura"
 *       provincia: "Guayas", canton: "Milagro",  // canton vacío en prefecturas
 *       actas_pct: 12.5,                         // % de actas validadas
 *       candidatos: [ { nombre: "…", lista: "1", votos: 1234 }, … ] },
 *     …
 *   ]
 * }
 */
function adaptar(raw) {
  // 1) Si la fuente ya viene en este formato, se usa tal cual.
  if (raw && Array.isArray(raw.dignidades)) return raw;

  // 2) EJEMPLO de mapeo (ajústalo a los nombres reales de los campos):
  // if (Array.isArray(raw.resultados)) {
  //   return {
  //     actualizado: raw.fechaCorte,
  //     dignidades: raw.resultados.map(r => ({
  //       tipo: r.dignidad === "ALCALDE" ? "alcaldia" : "prefectura",
  //       provincia: r.nombreProvincia,
  //       canton: r.nombreCanton || "",
  //       actas_pct: Number(r.porcentajeActas),
  //       candidatos: r.candidatos.map(c => ({ nombre: c.nombre, lista: c.lista, votos: Number(c.votos) }))
  //     }))
  //   };
  // }

  const claves = raw && typeof raw === "object" ? Object.keys(raw).slice(0, 12).join(", ") : typeof raw;
  throw new Error("La fuente tiene otro formato. Claves encontradas: " + claves + ". Ajusta adapter.js.");
}
