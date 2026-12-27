// Remplace, hors de Claude, la partie du moteur « Dashboard » utilisée par page.html :
// dash.data, dash.calc, dash.draw et dash.onData. Les données viennent de window.DONNEES.
window.dash = (() => {
  const calcs = {}, draws = {}, listeners = [];
  const data = (id) => {
    if (calcs[id]) {
      const { inputs, fn } = calcs[id];
      return { status: 'ok', data: fn(...inputs.map((i) => data(i).data)) };
    }
    const brut = window.DONNEES[id];
    if (brut === undefined) return { status: 'missing', data: [] };
    return { status: 'ok', data: typeof brut === 'string' ? d3.csvParse(brut) : brut };
  };
  const draw = (nom, fn) => {
    if (fn) { draws[nom] = fn; return; } // premier rendu au chargement complet
    document.querySelectorAll(`[data-draw="${nom}"]`).forEach((el) => draws[nom](el));
  };
  const tout = () => {
    Object.keys(draws).forEach((nom) => draw(nom));
    listeners.forEach((fn) => fn());
  };
  document.addEventListener('DOMContentLoaded', tout);
  let largeur = window.innerWidth;
  window.addEventListener('resize', () => {
    if (window.innerWidth !== largeur) { largeur = window.innerWidth; tout(); }
  });
  return { data, draw, calc: (id, def) => { calcs[id] = def; }, onData: (fn) => listeners.push(fn) };
})();
