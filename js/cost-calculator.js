/*
 * Running cost calculator on /diesel-vs-electric-vans/#calculator.
 * The starting figures are written into the page by _build/build.py from that
 * page's cost table. Everything is worked out in the browser; nothing is sent.
 */
(function () {
  'use strict';

  var LITRES_PER_GALLON = 4.546;
  var form = document.getElementById('cost-form');
  if (!form) return;
  var out = document.getElementById('cost-result');
  var error = document.getElementById('cost-error');

  // Returns the field's number, or null (and marks the field) if it's out of range.
  function read(name) {
    var input = form.elements[name];
    var text = input.value.replace(/[,\s]/g, '');
    var value = Number(text);
    var ok = text !== '' && isFinite(value) && value >= Number(input.dataset.min) && value <= Number(input.dataset.max);
    if (ok) input.removeAttribute('aria-invalid');
    else input.setAttribute('aria-invalid', 'true');
    return ok ? value : null;
  }

  function pounds(n) { return '£' + Math.round(n).toLocaleString('en-GB'); }
  function pence(n) { return n.toFixed(1) + 'p a mile'; }
  function show(id, text) { document.getElementById(id).textContent = text; }

  function update() {
    var v = {};
    var ok = true;
    ['miles', 'diesel', 'mpg', 'efficiency', 'home', 'rapid', 'share'].forEach(function (name) {
      v[name] = read(name);
      if (v[name] === null) ok = false;
    });
    error.hidden = ok;
    out.hidden = !ok;
    if (!ok) return;

    var dieselMile = v.diesel * LITRES_PER_GALLON / v.mpg;
    var share = v.share / 100;
    var electricMile = (v.home * share + v.rapid * (1 - share)) / v.efficiency;
    var dieselYear = dieselMile * v.miles / 100;
    var electricYear = electricMile * v.miles / 100;
    var saving = Math.round(dieselYear) - Math.round(electricYear);

    show('cost-out-diesel', pounds(dieselYear));
    show('cost-out-diesel-mile', pence(dieselMile));
    show('cost-out-electric', pounds(electricYear));
    show('cost-out-electric-mile', pence(electricMile));
    show('cost-out-verdict', saving === 0 ? 'The two cost the same.' :
      'Electric costs ' + pounds(Math.abs(saving)) + ' a year ' + (saving > 0 ? 'less' : 'more') + ' than diesel.');
  }

  form.addEventListener('input', update);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.addEventListener('reset', function () { setTimeout(update, 0); });
  document.getElementById('cost-calculator').hidden = false;
  update();
})();
