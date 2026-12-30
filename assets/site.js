(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var OPEN = 420, CLOSE = 960;

  function waltham() {
    var o = {};
    new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric" })
      .formatToParts(new Date()).forEach(function (p) { o[p.type] = +p.value; });
    return { mins: o.hour * 60 + o.minute, y: o.year, m: o.month, d: o.day };
  }
  function clock(m) {
    var h = Math.floor(m / 60), n = m % 60;
    return (h % 12 || 12) + (n ? ":" + (n < 10 ? "0" : "") + n : "") + (h < 12 ? " AM" : " PM");
  }

  var state = $("[data-state]");
  function status() {
    var t = waltham().mins, s;
    if (t >= OPEN && t < CLOSE) s = CLOSE - t <= 45 ? "Open now, closing soon at 4 PM" : "Open now, until 4 PM";
    else s = t < OPEN ? "Closed now. Opens at 7 this morning" : "Closed now. Opens at 7 tomorrow morning";
    if (state) { state.textContent = s; state.classList.toggle("is-open", t >= OPEN && t < CLOSE); }
  }
  status(); setInterval(status, 60000);

  /* The window: real sun position for Waltham, today, at the chosen minute. */
  var scene = $(".scene"), range = $("#hour");
  if (scene && range) {
    var now = waltham(), RAD = Math.PI / 180, LAT = 42.376 * RAD, LON = -71.237;
    var doy = Math.round((Date.UTC(now.y, now.m - 1, now.d) - Date.UTC(now.y, 0, 0)) / 864e5);
    var noonUTC = new Date(Date.UTC(now.y, now.m - 1, now.d, 12));
    var localNoon = +new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hourCycle: "h23", hour: "numeric" }).format(noonUTC);
    var offset = localNoon - 12;
    var B = 2 * Math.PI * (doy - 81) / 364;
    var eot = 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B);
    var decl = 23.44 * RAD * Math.sin(2 * Math.PI * (284 + doy) / 365);
    var sun = function (mins) {
      var solar = mins + eot + 4 * (LON - 15 * offset);
      var H = (solar / 4 - 180) * RAD;
      var alt = Math.asin(Math.sin(LAT) * Math.sin(decl) + Math.cos(LAT) * Math.cos(decl) * Math.cos(H));
      var az = Math.atan2(Math.sin(H), Math.cos(H) * Math.sin(LAT) - Math.tan(decl) * Math.cos(LAT));
      return { alt: alt / RAD, az: az / RAD };
    };
    /* altitude, sky top, sky bottom, darkness, lamp strength */
    var keys = [
      [-14, [16, 22, 44], [34, 44, 74], .62, 1], [-6, [38, 52, 96], [146, 116, 134], .46, 1],
      [-1, [78, 104, 152], [244, 176, 130], .28, .8], [4, [112, 152, 196], [252, 214, 164], .12, .2],
      [12, [104, 164, 214], [214, 230, 234], .02, 0], [30, [86, 158, 220], [202, 228, 240], 0, 0]
    ];
    var mix = function (a, b, t) { return a + (b - a) * t; };
    var rgb = function (a, b, t) { return "rgb(" + a.map(function (v, i) { return Math.round(mix(v, b[i], t)); }).join(",") + ")"; };
    var season = now.m === 12 || now.m < 4 ? "winter" : now.m < 6 ? "spring" : now.m < 10 ? "summer" : now.m === 10 ? "fall" : "late";
    scene.setAttribute("data-season", season);
    var cap = $("[data-cap]");
    var say = function (m) {
      if (m < OPEN) return "The café opens at 7 AM.";
      if (m < 660) return "Coffee, breakfast sandwiches and quiche.";
      if (m < CLOSE) return "Lunch is on: sandwiches, burritos, soup and salads.";
      return "The café is closed until 7 AM.";
    };
    var draw = function (m) {
      var s = sun(m), a = s.alt, i = 0;
      while (i < keys.length - 2 && a > keys[i + 1][0]) i++;
      var k = keys[i], n = keys[i + 1], t = Math.max(0, Math.min(1, (a - k[0]) / (n[0] - k[0]))), st = scene.style;
      st.setProperty("--sky-a", rgb(k[1], n[1], t)); st.setProperty("--sky-b", rgb(k[2], n[2], t));
      st.setProperty("--dark", mix(k[3], n[3], t).toFixed(3)); st.setProperty("--lamp", mix(k[4], n[4], t).toFixed(3));
      var x = 800 + s.az / 90 * 760, y = 415 - Math.min(a, 62) * 5.6;
      $(".sun", scene).setAttribute("transform", "translate(" + x.toFixed(1) + " " + y.toFixed(1) + ")");
      cap.innerHTML = "<b>" + clock(m) + "</b> " + say(m);
      range.setAttribute("aria-valuetext", clock(m) + ". " + say(m));
      range.style.setProperty("--v", (m - 300) / 900);
    };
    range.value = Math.max(300, Math.min(1200, now.mins));
    $(".day").hidden = false;
    range.addEventListener("input", function () { draw(+range.value); });
    draw(now.mins >= 300 && now.mins <= 1200 ? +range.value : now.mins);
  }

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
  var form = $(".build form"), out = $("[data-ticket]");
  if (form && out) {
    var get = function (n) { return $$('input[name="' + n + '"]:checked', form).map(function (i) { return i.value; }); };
    var low = function (s) { return /^(Swiss|Dijon)$/.test(s) ? (s === "Dijon" ? "dijon" : s) : s.toLowerCase(); };
    var list = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };
    var write = function () {
      var main = get("meat").concat(get("cheese")).filter(function (v) { return !/^No /.test(v); }).map(low);
      var extra = get("veg").concat(get("spread")).map(low), base = low(get("base")[0]);
      var on = /wrap/.test(base) ? " in a " + base : " on " + base;
      var s = main.length ? list(main) + on + (extra.length ? ", with " + list(extra) : "") : (extra.length ? list(extra) + on : "Start with something to put" + on);
      out.textContent = s.charAt(0).toUpperCase() + s.slice(1) + ".";
    };
    form.addEventListener("change", write); write();
  }
})();
