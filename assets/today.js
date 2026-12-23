(function () {
  var FAV_KEY = "wfb_favorite_beach";
  var root = document.getElementById("conditions");
  if (!root) return;

  var isTodayPage = root.getAttribute("data-page") === "today";
  var statusEl = document.getElementById("cond-status");
  var alertEl = document.getElementById("cond-alerts");
  var tideEl = document.getElementById("cond-tides");
  var redEl = document.getElementById("cond-redtide");
  var cardEl = document.getElementById("trip-card");
  var beachSel = document.getElementById("cond-beach");
  var dateInp = document.getElementById("cond-date");
  var favBtn = document.getElementById("cond-fav");
  var shareBtn = document.getElementById("cond-share");
  var copyBtn = document.getElementById("cond-copy");

  function $(id) { return document.getElementById(id); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c];
    });
  }
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function isoDate(d) {
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }
  function nyToday() {
    var parts = new Intl.DateTimeFormat("en-CA", { timeZone: "America/New_York", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(new Date());
    var map = {};
    parts.forEach(function (p) { map[p.type] = p.value; });
    return map.year + "-" + map.month + "-" + map.day;
  }
  function stamp(d) {
    try {
      return new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", dateStyle: "medium", timeStyle: "short" }).format(d) + " ET";
    } catch (e) {
      return d.toISOString();
    }
  }
  function parseStamp(v) {
    if (v == null || v === "") return null;
    if (typeof v === "number") return new Date(v);
    var d = new Date(v);
    return isNaN(d.getTime()) ? null : d;
  }
  function hoursAgo(d) {
    return (Date.now() - d.getTime()) / 36e5;
  }
  function miles(aLat, aLon, bLat, bLon) {
    var R = 3958.8;
    var toR = Math.PI / 180;
    var dLat = (bLat - aLat) * toR;
    var dLon = (bLon - aLon) * toR;
    var s = Math.sin(dLat / 2) * Math.sin(dLat / 2) +
      Math.cos(aLat * toR) * Math.cos(bLat * toR) * Math.sin(dLon / 2) * Math.sin(dLon / 2);
    return 2 * R * Math.asin(Math.min(1, Math.sqrt(s)));
  }
  function fmtMiles(n) {
    if (n < 0.1) return "under 0.1 miles";
    return n.toFixed(1) + " miles";
  }
  function tideClock(t) {
    var m = String(t || "").match(/(\d{4}-\d{2}-\d{2}) (\d{2}):(\d{2})/);
    if (!m) return t;
    var h = parseInt(m[2], 10);
    var ap = h >= 12 ? "p.m." : "a.m.";
    var h12 = h % 12;
    if (!h12) h12 = 12;
    return h12 + ":" + m[3] + " " + ap;
  }
  function readFav() {
    try { return localStorage.getItem(FAV_KEY) || ""; } catch (e) { return ""; }
  }
  function writeFav(slug) {
    try {
      if (slug) localStorage.setItem(FAV_KEY, slug);
      else localStorage.removeItem(FAV_KEY);
    } catch (e) {}
  }
  function query() {
    var p = new URLSearchParams(location.search);
    return { beach: p.get("beach") || "", date: p.get("date") || "" };
  }
  function setStatus(msg) {
    if (statusEl) statusEl.textContent = msg;
  }
  function missing(title, detail) {
    return '<p class="cond-missing"><strong>Missing data.</strong> ' + esc(title) + (detail ? " " + esc(detail) : "") + "</p>";
  }
  function stale(detail) {
    return '<p class="cond-stale"><strong>Stale data.</strong> ' + esc(detail) + "</p>";
  }

  function nearestStation(beach, stations) {
    var best = null;
    stations.forEach(function (s) {
      var d = miles(beach.lat, beach.lon, s.lat, s.lon);
      if (!best || d < best.miles) best = { station: s, miles: d };
    });
    return best;
  }

  function fetchJson(url, headers) {
    return fetch(url, { headers: headers || {}, cache: "no-store" }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    });
  }

  function loadTides(station, dateIso) {
    var ymd = dateIso.replace(/-/g, "");
    var url = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station=" + encodeURIComponent(station.id) +
      "&product=predictions&datum=MLLW&time_zone=lst_ldt&interval=hilo&units=english&format=json&begin_date=" + ymd + "&end_date=" + ymd;
    var retrieved = new Date();
    return fetchJson(url).then(function (j) {
      if (j.error) throw new Error(j.error.message || "NOAA error");
      var preds = j.predictions || [];
      if (!preds.length) throw new Error("No predictions for that date");
      return { predictions: preds, retrieved: retrieved, url: url };
    });
  }

  function loadAlerts(beach) {
    var retrieved = new Date();
    var land = "https://api.weather.gov/alerts/active?point=" + beach.lat.toFixed(4) + "," + beach.lon.toFixed(4);
    var gulfLon = (beach.lon - 0.04).toFixed(4);
    var gulf = "https://api.weather.gov/alerts/active?point=" + beach.lat.toFixed(4) + "," + gulfLon;
    var headers = { Accept: "application/geo+json" };
    return Promise.all([
      fetchJson(land, headers).catch(function (e) { return { error: e }; }),
      fetchJson(gulf, headers).catch(function (e) { return { error: e }; })
    ]).then(function (pair) {
      if (pair[0].error && pair[1].error) throw pair[0].error;
      var seen = {};
      var features = [];
      pair.forEach(function (j) {
        (j.features || []).forEach(function (f) {
          var id = (f.properties && (f.properties.id || f.id)) || JSON.stringify(f.properties && f.properties.headline);
          if (!seen[id]) { seen[id] = true; features.push(f); }
        });
      });
      var updated = parseStamp((pair[0].updated || pair[1].updated));
      return { features: features, retrieved: retrieved, updated: updated, landOk: !pair[0].error, gulfOk: !pair[1].error };
    });
  }

  function loadRedTide(beach) {
    var retrieved = new Date();
    var url = "https://gis.myfwc.com/mapping/rest/services/Projects_FWC/HAB_forDEP_Dashboard/MapServer/0/query?where=1%3D1&outFields=HAB_ID,SampleDate_t,LOCATION,LATITUDE,LONGITUDE,Abundance,ExportDate&returnGeometry=false&f=json&resultRecordCount=2000";
    return fetchJson(url).then(function (j) {
      var feats = j.features || [];
      if (!feats.length) throw new Error("FWC returned no samples");
      var nearest = null;
      var exportDate = null;
      feats.forEach(function (f) {
        var a = f.attributes || {};
        var lat = parseFloat(a.LATITUDE);
        var lon = parseFloat(a.LONGITUDE);
        if (!isFinite(lat) || !isFinite(lon)) return;
        var d = miles(beach.lat, beach.lon, lat, lon);
        if (!nearest || d < nearest.miles) nearest = { miles: d, attr: a };
        var ed = parseStamp(a.ExportDate);
        if (ed && (!exportDate || ed > exportDate)) exportDate = ed;
      });
      if (!nearest) throw new Error("FWC samples had no coordinates");
      return { nearest: nearest, exportDate: exportDate, retrieved: retrieved, count: feats.length };
    });
  }

  function renderAlerts(result) {
    if (!alertEl) return;
    if (!result || result.error) {
      alertEl.innerHTML = missing("NWS alerts did not load.", "Open the National Weather Service link below.");
      return;
    }
    var html = "";
    if (result.updated && hoursAgo(result.updated) > 6) {
      html += stale("The NWS feed timestamp is more than 6 hours old.");
    }
    if (!result.landOk || !result.gulfOk) {
      html += '<p class="note">One of the two NWS point checks failed. The list below is incomplete.</p>';
    }
    if (!result.features.length) {
      html += "<p>NWS listed no active alerts for this beach point or the nearby Gulf point.</p>";
    } else {
      html += '<ul class="cond-alert-list">' + result.features.map(function (f) {
        var p = f.properties || {};
        return "<li><strong>" + esc(p.event || "Alert") + "</strong>" +
          (p.headline ? "<p>" + esc(p.headline) + "</p>" : "") +
          (p.instruction ? "<p>" + esc(p.instruction) + "</p>" : "") +
          '<p class="note">Sent ' + esc(p.sent || "time not given") +
          (p.expires ? ". Expires " + esc(p.expires) : "") + ".</p></li>";
      }).join("") + "</ul>";
    }
    html += '<p class="note">NWS feed updated ' + esc(result.updated ? stamp(result.updated) : "time not given") +
      ". Retrieved " + esc(stamp(result.retrieved)) + ". Alerts can change after this page loads.</p>";
    alertEl.innerHTML = html;
  }

  function renderTides(beach, near, result, dateIso) {
    if (!tideEl) return;
    if (!near) {
      tideEl.innerHTML = missing("No NOAA station catalog was available.");
      return;
    }
    var head = "<p>Nearest NOAA tide station: <a href=\"https://tidesandcurrents.noaa.gov/stationhome.html?id=" +
      esc(near.station.id) + "\" rel=\"nofollow noopener\">" + esc(near.station.name) + " (" + esc(near.station.id) +
      ")</a>, " + esc(fmtMiles(near.miles)) + " from the map position used for " + esc(beach.name) + ".</p>";
    if (!result || result.error) {
      tideEl.innerHTML = head + missing("NOAA tide predictions did not load.", "Open the station page for the official table.");
      return;
    }
    var rows = result.predictions.map(function (p) {
      var kind = p.type === "H" ? "High" : (p.type === "L" ? "Low" : p.type);
      return "<tr><td>" + esc(kind) + "</td><td>" + esc(tideClock(p.t)) + "</td><td>" + esc(p.v) + " ft MLLW</td></tr>";
    }).join("");
    var lows = result.predictions.filter(function (p) { return p.type === "L"; });
    var morning = lows.filter(function (p) {
      var m = String(p.t).match(/ (\d{2}):/);
      return m && parseInt(m[1], 10) < 12;
    });
    var shell = "";
    if (morning.length) {
      shell = "<p>Morning low tide at this station is " + morning.map(function (p) { return esc(tideClock(p.t)); }).join(", ") +
        " Shelling still depends on the beach, the wind, and the rules for live shells.</p>";
    } else if (lows.length) {
      shell = "<p>This station has no morning low tide on " + esc(dateIso) + ". The low tides listed are later in the day.</p>";
    }
    tideEl.innerHTML = head +
      "<p>Predictions for " + esc(dateIso) + ". These are astronomical predictions, not a water-level measurement. Wind and weather can move the actual tide.</p>" +
      shell +
      '<div class="tablewrap"><table class="stats"><thead><tr><th>Tide</th><th>Time</th><th>Height</th></tr></thead><tbody>' +
      rows + "</tbody></table></div>" +
      '<p class="note">NOAA predictions retrieved ' + esc(stamp(result.retrieved)) + ".</p>";
  }

  function renderRed(result) {
    if (!redEl) return;
    if (!result || result.error) {
      redEl.innerHTML = missing("FWC red tide samples did not load.", "Open the FWC status page and daily sample map.");
      return;
    }
    var a = result.nearest.attr;
    var html = "";
    if (result.exportDate && hoursAgo(result.exportDate) > 36) {
      html += stale("FWC export time is more than 36 hours old. Use the live FWC map.");
    }
    html += "<p>Nearest sample in the current FWC eight-day map: <strong>" + esc(a.Abundance || "abundance not given") +
      "</strong> at " + esc(a.LOCATION || "location not given") + ", " + esc(fmtMiles(result.nearest.miles)) + " away.</p>";
    html += "<p>Sample date: " + esc((a.SampleDate_t || "").trim() || "not given") +
      ". FWC export: " + esc(result.exportDate ? stamp(result.exportDate) : "not given") +
      ". Retrieved " + esc(stamp(result.retrieved)) + ".</p>";
    html += "<p>This is the FWC abundance category for that sample. It is not a swimming score, and a distant sample does not describe every Sarasota beach.</p>";
    redEl.innerHTML = html;
  }

  function lowTideLine(tideResult) {
    if (!tideResult || !tideResult.predictions) return "Tide predictions unavailable";
    var lows = tideResult.predictions.filter(function (p) { return p.type === "L"; });
    if (!lows.length) return "No low tide listed for this date";
    return lows.map(function (p) { return tideClock(p.t) + " (" + p.v + " ft)"; }).join("; ");
  }

  function renderCard(beach, dateIso, near, tides, alerts, red) {
    if (!cardEl) return;
    var alertText = "NWS alerts unavailable";
    if (alerts && !alerts.error) {
      alertText = alerts.features.length ? alerts.features.map(function (f) { return (f.properties || {}).event || "Alert"; }).join("; ") : "No active NWS alerts listed";
    }
    var redText = "FWC sample unavailable";
    if (red && !red.error) {
      redText = (red.nearest.attr.Abundance || "category not given") + " at " + (red.nearest.attr.LOCATION || "nearby sample") +
        " (" + fmtMiles(red.nearest.miles) + ")";
    }
    var share = location.origin + "/today/?beach=" + encodeURIComponent(beach.slug) + "&date=" + encodeURIComponent(dateIso);
    cardEl.innerHTML =
      "<h2>Trip card</h2>" +
      "<p><strong>" + esc(beach.name) + "</strong> · " + esc(dateIso) + "</p>" +
      "<p>Low tide: " + esc(lowTideLine(tides)) + "</p>" +
      "<p>NOAA station: " + esc(near ? near.station.name + " (" + fmtMiles(near.miles) + ")" : "unavailable") + "</p>" +
      "<p>NWS: " + esc(alertText) + "</p>" +
      "<p>FWC red tide: " + esc(redText) + "</p>" +
      "<p class=\"note\">This card repeats the source readings. It is not a safety rating. Read the official warnings above.</p>" +
      '<p class="note">Share link: <a href="' + esc(share) + '">' + esc(share) + "</a></p>";
    cardEl.setAttribute("data-share", share);
  }

  function updateFavButton(slug) {
    if (!favBtn) return;
    var fav = readFav();
    favBtn.textContent = fav === slug ? "Remove favorite beach" : "Save as favorite beach";
    favBtn.setAttribute("aria-pressed", fav === slug ? "true" : "false");
  }

  function currentBeach(data) {
    var slug = (beachSel && beachSel.value) || root.getAttribute("data-beach") || "";
    return data.beaches.filter(function (b) { return b.slug === slug; })[0] || data.beaches[0];
  }

  function currentDate() {
    var v = dateInp && dateInp.value;
    return v || nyToday();
  }

  function syncUrl(beach, dateIso) {
    if (!isTodayPage || !window.history || !history.replaceState) return;
    var url = "/today/?beach=" + encodeURIComponent(beach.slug) + "&date=" + encodeURIComponent(dateIso);
    history.replaceState(null, "", url);
  }

  function run(data) {
    var beach = currentBeach(data);
    var dateIso = currentDate();
    if (beachSel) beachSel.value = beach.slug;
    if (dateInp) dateInp.value = dateIso;
    updateFavButton(beach.slug);
    syncUrl(beach, dateIso);
    setStatus("Loading NOAA tides, NWS alerts, and FWC samples for " + beach.name + ".");
    var near = nearestStation(beach, data.stations || []);
    var tideP = near ? loadTides(near.station, dateIso).catch(function (e) { return { error: e }; }) : Promise.resolve({ error: true });
    var alertP = loadAlerts(beach).catch(function (e) { return { error: e }; });
    var redP = loadRedTide(beach).catch(function (e) { return { error: e }; });
    Promise.all([tideP, alertP, redP]).then(function (parts) {
      renderTides(beach, near, parts[0], dateIso);
      renderAlerts(parts[1]);
      renderRed(parts[2]);
      renderCard(beach, dateIso, near, parts[0].error ? null : parts[0], parts[1], parts[2]);
      var fails = [];
      if (!near || parts[0].error) fails.push("tides");
      if (parts[1].error) fails.push("NWS alerts");
      if (parts[2].error) fails.push("FWC samples");
      setStatus(fails.length ? "Some sources did not load: " + fails.join(", ") + ". Official links stay below." : "Sources loaded for " + beach.name + ".");
    });
  }

  fetch("/assets/conditions.json").then(function (r) {
    if (!r.ok) throw new Error("catalog");
    return r.json();
  }).then(function (data) {
    var q = query();
    var startSlug = root.getAttribute("data-beach") || q.beach || readFav() || "siesta-beach";
    if (beachSel) {
      beachSel.innerHTML = data.beaches.map(function (b) {
        return '<option value="' + esc(b.slug) + '">' + esc(b.name) + "</option>";
      }).join("");
      if (data.beaches.some(function (b) { return b.slug === startSlug; })) beachSel.value = startSlug;
    } else {
      root.setAttribute("data-beach", startSlug);
    }
    if (dateInp) dateInp.value = q.date || nyToday();
    if (beachSel) beachSel.addEventListener("change", function () { run(data); });
    if (dateInp) dateInp.addEventListener("change", function () { run(data); });
    if (favBtn) favBtn.addEventListener("click", function () {
      var slug = currentBeach(data).slug;
      writeFav(readFav() === slug ? "" : slug);
      updateFavButton(slug);
    });
    if (shareBtn) shareBtn.addEventListener("click", function () {
      var beach = currentBeach(data);
      var dateIso = currentDate();
      var url = location.origin + "/today/?beach=" + encodeURIComponent(beach.slug) + "&date=" + encodeURIComponent(dateIso);
      if (navigator.share) {
        navigator.share({ title: beach.name + " trip card", url: url }).then(function () {
          setStatus("Trip card shared.");
        }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () { setStatus("Trip link copied."); });
      }
    });
    if (copyBtn) copyBtn.addEventListener("click", function () {
      var url = (cardEl && cardEl.getAttribute("data-share")) || location.href;
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { setStatus("Trip link copied."); });
    });
    run(data);
  }).catch(function () {
    setStatus("The station list did not load. Use the official links on this page.");
    if (tideEl) tideEl.innerHTML = missing("The local station list did not load.");
    if (alertEl) alertEl.innerHTML = missing("Alerts were not requested because the station list did not load.");
    if (redEl) redEl.innerHTML = missing("FWC samples were not requested because the station list did not load.");
  });
})();
