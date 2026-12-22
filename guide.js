// Offline copy, and the "What's on" list. No tracking; the only request is for this site's own events.json.
if ("serviceWorker" in navigator && location.protocol !== "file:") {
  navigator.serviceWorker.register("sw.js").catch(function () {});
}

(function () {
  var LISTING = "https://www.mansfieldmtbuller.com.au/listing/";
  var STALE_DAYS = 21; // if the daily update stops, stop showing the list rather than show old news
  var section = document.getElementById("whatson");
  var list = document.getElementById("events-list");
  if (!section || !list || location.protocol === "file:") return;

  function toDate(text) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(text);
    return m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3])) : null;
  }
  function today() {
    var n = new Date();
    return new Date(Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()));
  }
  var DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function when(start, end) {
    var day = start.getUTCDate() + " " + MONTHS[start.getUTCMonth()];
    if (end.getTime() === start.getTime()) return DAYS[start.getUTCDay()] + " " + day;
    if (start.getUTCMonth() === end.getUTCMonth()) {
      return start.getUTCDate() + " to " + end.getUTCDate() + " " + MONTHS[end.getUTCMonth()];
    }
    return day + " to " + end.getUTCDate() + " " + MONTHS[end.getUTCMonth()];
  }
  function text(tag, cls, value) {
    var el = document.createElement(tag);
    el.className = cls;
    el.textContent = value; // text only, never markup
    return el;
  }

  function render(data) {
    var updated = toDate(data && data.updated);
    var now = today();
    if (!updated || (now - updated) / 864e5 > STALE_DAYS || !Array.isArray(data.events)) return;
    var shown = 0;
    data.events.slice(0, 30).forEach(function (e) {
      var start = toDate(e && e.start), end = toDate(e && e.end);
      if (!start || !end || end < start || end < now || typeof e.title !== "string" || !e.title) return;
      var li = document.createElement("li");
      li.appendChild(text("span", "when", when(start, end)));
      var what = text("span", "what", "");
      if (typeof e.url === "string" && e.url.indexOf(LISTING) === 0) {
        var a = document.createElement("a");
        a.href = e.url;
        a.target = "_blank";
        a.rel = "noopener noreferrer";
        a.textContent = e.title.slice(0, 120);
        what.appendChild(a);
      } else {
        what.textContent = e.title.slice(0, 120);
      }
      li.appendChild(what);
      if (typeof e.town === "string" && e.town) li.appendChild(text("span", "where", e.town.slice(0, 40)));
      list.appendChild(li);
      shown += 1;
    });
    if (shown) section.hidden = false;
  }

  fetch("events.json", { cache: "no-cache" })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (data) { if (data) render(data); })
    .catch(function () {});
})();

// Games page: pick how many are playing and only the games that fit stay on the shelf.
(function () {
  var box = document.getElementById("players"), shelf = document.getElementById("shelf"), found = document.getElementById("found");
  if (!box || !shelf || !found) return;
  var buttons = [].slice.call(box.querySelectorAll("button")), games = [].slice.call(shelf.children);
  function show(n) {
    var count = 0;
    games.forEach(function (g) {
      var fits = !n || (n >= +g.dataset.min && n <= +g.dataset.max);
      g.hidden = !fits;
      if (fits) count += 1;
    });
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(+b.dataset.n === n)); });
    found.textContent = n ? count + " games fit. Tap the number again to see them all." : "Pick a number to see which games fit.";
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("button");
    if (b) show(b.getAttribute("aria-pressed") === "true" ? 0 : +b.dataset.n);
  });
  show(0);
  box.hidden = false;
})();
