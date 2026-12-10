// Moving from trcncpd.com to teachercpd.bsoedu.org. Browsers keep each address's saved data separately, so the
// forwarding page on trcncpd.com passes this device's saved progress and sign-in across once, in the address's
// #fragment (never sent to any server). Only "trcn…" keys are accepted, and nothing already saved here is overwritten.
(function () {
  var h = location.hash;
  if (h.indexOf("#hv=") !== 0) return;
  var to = "#/";
  try {
    var p = new URLSearchParams(h.slice(1));
    to = p.get("to") || "#/";
    if (to.charAt(0) !== "#") to = "#/";
    var b64 = (p.get("hv") || "").replace(/-/g, "+").replace(/_/g, "/");
    var bin = atob(b64), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    var data = JSON.parse(new TextDecoder().decode(bytes));
    for (var k in data) {
      if (Object.prototype.hasOwnProperty.call(data, k) && /^trcn[\w.-]{0,80}$/.test(k) && typeof data[k] === "string" && localStorage.getItem(k) === null) localStorage.setItem(k, data[k]);
    }
    localStorage.setItem("trcn-handover", new Date().toISOString());
  } catch (e) { /* nothing usable: carry on without it */ }
  history.replaceState(null, "", location.pathname + location.search + to);
})();
