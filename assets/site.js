(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var OPEN = 420, CLOSE = 960;

  function waltham() {
    var o = {};
    new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hourCycle: "h23", hour: "numeric", minute: "numeric" })
      .formatToParts(new Date()).forEach(function (p) { o[p.type] = +p.value; });
    return o.hour * 60 + o.minute;
  }
  var state = $("[data-state]");
  function status() {
    var t = waltham(), s;
    if (t >= OPEN && t < CLOSE) s = CLOSE - t <= 45 ? "Open now, closing soon at 4 PM" : "Open now, until 4 PM";
    else s = t < OPEN ? "Closed now. Opens at 7 this morning" : "Closed now. Opens at 7 tomorrow morning";
    if (state) { state.textContent = s; state.classList.toggle("is-open", t >= OPEN && t < CLOSE); }
  }
  status(); setInterval(status, 60000);

  /* What is in the cup, top layer first: [label, share of the cup, colour] */
  var CUPS = {
    espresso: [["Crema", .05, "#d9a24e"], ["Espresso", .2, "#5a3420"]],
    latte: [["A little foam", .1, "#fbf8f1"], ["Steamed milk", .58, "#e6cfae"], ["Espresso", .22, "#5a3420"]],
    cappuccino: [["Mostly foam", .46, "#fbf8f1"], ["Steamed milk", .22, "#e6cfae"], ["Espresso", .22, "#5a3420"]],
    mocha: [["A little foam", .1, "#fbf8f1"], ["Steamed milk", .4, "#e6cfae"], ["Chocolate", .18, "#8a4b2f"], ["Espresso", .22, "#4a2918"]],
    americano: [["Espresso", .24, "#5a3420"], ["Hot water", .58, "#7cc4ee"]],
    matcha: [["Matcha steamed in milk", .88, "#8fcf6a"]]
  };
  var cup = $(".cup");
  if (cup) {
    var key = $("[data-key]"), layers = $$(".ly", cup), buttons = $$("[data-drink]");
    var fill = function (name) {
      var ls = CUPS[name], total = ls.reduce(function (s, l) { return s + l[1]; }, 0), y = 234 - total * 194;
      layers.forEach(function (r, i) {
        var l = ls[i], h = l ? l[1] * 194 : 0;
        r.style.transform = "translateY(" + (l ? y : 234) + "px) scaleY(" + h / 200 + ")";
        if (l) r.style.fill = l[2];
        y += h;
      });
      key.innerHTML = ls.map(function (l) { return '<li style="--c:' + l[2] + '">' + l[0] + "</li>"; }).join("");
      buttons.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-drink") === name); });
    };
    buttons.forEach(function (b) { b.addEventListener("click", function () { fill(b.getAttribute("data-drink")); }); });
    fill("latte");
  }

  /* Sandwich ticket. Stays on the page. */
  var form = $(".build form"), out = $("[data-ticket]"), total = $("[data-total]");
  if (form && out) {
    var get = function (n) { return $$('input[name="' + n + '"]:checked', form).map(function (i) { return i.value; }); };
    var low = function (s) { return /^(Swiss|Dijon)$/.test(s) ? (s === "Dijon" ? "dijon" : s) : s.toLowerCase(); };
    var list = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };
    var write = function () {
      var main = get("meat").concat(get("cheese")).filter(function (v) { return !/^No /.test(v); }).map(low);
      var extra = get("veg").concat(get("spread")).map(low), base = low(get("base")[0]);
      var on = /wrap/.test(base) ? " in a " + base : " on " + base;
      var s = main.length ? list(main) + on + (extra.length ? ", with " + list(extra) : "") : (extra.length ? list(extra) + on : "Start with something to put" + on);
      total.textContent = get("meat")[0] === "No meat" ? "$12" : "$15";
      out.textContent = s.charAt(0).toUpperCase() + s.slice(1) + ".";
    };
    form.addEventListener("change", write); write();
  }
})();
