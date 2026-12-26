// Menu điện thoại, gợi ý tìm kiếm trong header, trang kết quả tìm kiếm. Dữ liệu: window.SAN_PHAM (san-pham.js).
(function () {
  var root = document.body.dataset.root || "";
  var data = window.SAN_PHAM || [];
  // Bỏ dấu để "xop hoi" tìm ra "Xốp hơi"
  var norm = function (s) {
    return s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d");
  };
  var esc = function (s) {
    return s.replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; });
  };
  var find = function (q) {
    var words = norm(q).split(/\s+/).filter(Boolean);
    if (!words.length) return [];
    return data.filter(function (p) {
      var t = norm(p.n + " " + p.c);
      return words.every(function (w) { return t.indexOf(w) > -1; });
    });
  };

  var burger = document.querySelector(".burger");
  var nav = document.getElementById("nav");
  if (burger) burger.addEventListener("click", function () {
    var open = nav.classList.toggle("open");
    burger.setAttribute("aria-expanded", open);
    burger.setAttribute("aria-label", open ? "Đóng menu" : "Mở menu");
  });
  // Bấm link #neo trong menu điện thoại thì đóng menu
  nav.addEventListener("click", function (e) {
    if (e.target.closest("a") && nav.classList.contains("open")) burger.click();
  });

  var input = document.getElementById("q");
  var box = document.querySelector(".suggest");
  var active = -1;
  var render = function () {
    var q = input.value.trim();
    var hits = find(q);
    active = -1;
    if (!q) { box.hidden = true; return; }
    box.innerHTML = hits.slice(0, 6).map(function (p) {
      return '<a href="' + root + "san-pham/" + p.s + '/"><img src="' + root + "img/sp/" + p.s + '.jpg" alt="" loading="lazy"><span>' +
        esc(p.n) + "<small>" + esc(p.c) + "</small></span></a>";
    }).join("") + '<a class="all" href="' + root + "tim-kiem/?q=" + encodeURIComponent(q) + '">' +
      (hits.length ? "Xem tất cả " + hits.length + " kết quả" : "Không thấy sản phẩm, xem trang tìm kiếm") + "</a>";
    box.hidden = false;
  };
  input.addEventListener("input", render);
  input.addEventListener("focus", render);
  input.addEventListener("keydown", function (e) {
    var links = box.querySelectorAll("a");
    if (box.hidden || !links.length) return;
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      active = (active + (e.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
      links.forEach(function (a, i) { a.classList.toggle("on", i === active); });
    } else if (e.key === "Enter" && active > -1) {
      e.preventDefault();
      links[active].click();
    } else if (e.key === "Escape") {
      box.hidden = true;
    }
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".search")) box.hidden = true;
  });

  // Trang tim-kiem/?q=...
  var list = document.getElementById("kq");
  if (list) {
    var q = new URLSearchParams(location.search).get("q") || "";
    input.value = q;
    if (q.trim()) {
      var hits = find(q);
      document.getElementById("kq-title").textContent = hits.length + " sản phẩm cho “" + q + "”";
      document.getElementById("kq-sub").textContent = hits.length ? "Bấm vào sản phẩm để xem thông số và liên hệ báo giá." : "";
      list.innerHTML = hits.map(function (p) {
        return '<a class="card" href="' + root + "san-pham/" + p.s + '/"><span class="card-img"><img src="' + root + "img/sp/" + p.s +
          '.jpg" alt="' + esc(p.n) + '" width="600" height="600" loading="lazy"></span><span class="card-body"><span class="card-name">' +
          esc(p.n) + '</span><span class="card-price">Liên hệ: <b>0325.738.883</b></span></span></a>';
      }).join("");
      document.getElementById("kq-empty").hidden = hits.length > 0;
    }
  }
})();
