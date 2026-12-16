/* Haveo — Zones d'intervention.
   1) navigation + révélations au scroll
   2) hero « zoom au scroll » (départements et villes) — défilement natif, aucun blocage de la molette
   3) carrousel courbe WebGL du hub (shaders et ressorts adaptés du composant « 3D Curved Carousel », 21st.dev)
*/
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  /* ---------- 1) nav + reveal ---------- */
  function initNav() {
    var nav = document.getElementById('navbar'), toggle = document.getElementById('navToggle'), menu = document.getElementById('mobileMenu');
    if (!nav) return;
    var tick = function () { nav.classList.toggle('scrolled', window.scrollY > 60); };
    window.addEventListener('scroll', tick, { passive: true }); tick();
    if (toggle && menu) {
      toggle.addEventListener('click', function () { toggle.classList.toggle('open'); menu.classList.toggle('open'); });
      menu.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { toggle.classList.remove('open'); menu.classList.remove('open'); }); });
    }
  }
  function initReveal() {
    var els = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window) || reduce.matches) { els.forEach(function (e) { e.classList.add('visible'); }); return; }
    var io = new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('visible'); io.unobserve(x.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (e) { io.observe(e); });
  }

  /* ---------- 2) hero zoom ---------- */
  function initHero() {
    var hero = document.querySelector('.zh');
    if (!hero) return;
    var clip = hero.querySelector('.zh-clip'), img = hero.querySelector('.zh-img'), title = hero.querySelector('.zh-title'),
        left = hero.querySelector('.zh-eyebrow'), right = hero.querySelector('.zh-h1'), hint = hero.querySelector('.zh-hint');
    var ratio = parseFloat(img.getAttribute('data-ratio')) || 1.5;
    var smooth = function (t) { return t * t * (3 - 2 * t); };
    var lerp = function (a, b, t) { return a + (b - a) * t; };
    var cov = function (w, h) { return Math.max(w / ratio, h); };
    if (img.tagName === 'IMG') {
      var setR = function () { if (img.naturalWidth) { ratio = img.naturalWidth / img.naturalHeight; if (VW) measure(); render(true); } };
      if (img.complete) setR(); else img.addEventListener('load', setR);
    }
    var VW = 0, VH = 0, lastP = -1, ticking = false;
    var root = document.documentElement;

    if (reduce.matches) { root.classList.add('zh-still'); title.style.opacity = '1'; if (hint) hint.style.display = 'none'; return; }

    function measure() { VW = window.innerWidth; VH = window.innerHeight; img.style.width = Math.max(VW, VH * ratio).toFixed(1) + 'px'; img.style.height = Math.max(VH, VW / ratio).toFixed(1) + 'px'; }
    function render(force) {
      if (!VW) return;
      var p = Math.min(1, Math.max(0, window.scrollY / (0.7 * VH)));
      if (!force && Math.abs(p - lastP) < 0.0005) return;
      lastP = p;
      var e = smooth(p);
      var w0 = Math.min(300, VW * 0.72), h0 = Math.min(400, VH * 0.5);
      var w = lerp(w0, VW, e), h = lerp(h0, VH, e);
      var s = cov(w, h) / cov(VW, VH);
      clip.style.clipPath = 'inset(' + ((VH - h) / 2).toFixed(1) + 'px ' + ((VW - w) / 2).toFixed(1) + 'px round ' + lerp(24, 0, e).toFixed(1) + 'px)';
      img.style.transform = 'translate(-50%,-50%) scale(' + s.toFixed(4) + ')';
      hero.style.setProperty('--shade', (0.95 - 0.45 * e).toFixed(2));
      var shift = e * 60;
      left.style.transform = 'translate3d(' + (-shift).toFixed(2) + 'vw,0,0)';
      right.style.transform = 'translate3d(' + shift.toFixed(2) + 'vw,0,0)';
      title.style.opacity = String(1 - smooth(Math.min(1, Math.max(0, (p - 0.5) / 0.45))));
      if (hint) hint.style.opacity = String(Math.max(0, 1 - p * 4));
    }
    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(function () { ticking = false; render(false); }); } }
    measure(); render(true);
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', function () { measure(); render(true); });
  }

  /* ---------- 3) carrousel courbe du hub ---------- */
  var VERT =
    'attribute vec2 aPos;uniform vec2 uRes;uniform vec2 uSize;uniform float uX;uniform float uBend;uniform float uVel;uniform float uIntro;uniform float uLift;' +
    'varying vec2 vUv;varying float vX;' +
    'void main(){vec2 p=vec2(uX+(aPos.x-.5)*uSize.x,(aPos.y-.5)*uSize.y);p.y-=(1.-uIntro)*uSize.y*.9;vec2 n=p/(uRes*.5);float x=clamp(n.x,-1.4,1.4);' +
    'n.y*=1.+uBend*x*x;n.y+=uVel*.05*sin(aPos.x*3.14159)*(aPos.y-.5);n.x*=1.-.06*uBend*x*x;n.y+=uLift;vUv=aPos;vX=x;gl_Position=vec4(n,0.,1.);}';
  var FRAG =
    'precision highp float;uniform sampler2D uTex;uniform vec2 uSize;uniform float uAspect;uniform float uVel;uniform float uIntro;uniform float uReady;' +
    'varying vec2 vUv;varying float vX;' +
    'float box(vec2 q,vec2 b,float r){vec2 d=abs(q)-b+r;return length(max(d,0.))+min(max(d.x,d.y),0.)-r;}' +
    'void main(){float a=uSize.x/uSize.y;vec2 uv=vUv-.5;if(uAspect>a)uv.x*=a/uAspect;else uv.y*=uAspect/a;uv=uv+.5;' +
    'float ca=(.0010+.0024*vX*vX)*(1.+abs(uVel)*1.2);' +
    'vec3 c=vec3(texture2D(uTex,uv+vec2(ca,0.)).r,texture2D(uTex,uv).g,texture2D(uTex,uv-vec2(ca,0.)).b);' +
    'c=mix(vec3(.04,.21,.21),c,uReady);c*=1.-.42*min(1.,vX*vX);' +
    'float d=box((vUv-.5)*uSize,uSize*.5,16.);float rim=smoothstep(-5.,0.,d);c+=rim*.10;' +
    'float al=smoothstep(.75,-.75,d)*uIntro;gl_FragColor=vec4(c*al,al);}';

  var wrap = function (i, n) { return n > 0 ? ((i % n) + n) % n : 0; };
  var offsetOf = function (i, pos, n) { return wrap(i - pos + n / 2, n) - n / 2; };
  var restFor = function (pos, vel, max) { max = max || 3; return Math.round(pos + Math.max(-max, Math.min(max, vel * 0.18))); };
  var springStep = function (pos, vel, target, dt, omega) { omega = omega || 11; var a = (target - pos) * omega * omega - vel * 2 * omega; var v = vel + a * dt; return [pos + v * dt, v]; };
  var cardSize = function (w, h) { var cw = Math.min(w < 640 ? w * 0.56 : w * 0.2, h * 0.33); return [Math.round(cw), Math.round(cw * 1.25)]; };
  var pad2 = function (n) { return n < 10 ? '0' + n : String(n); };

  function makeCard(img, s) {
    var W = 640, H = 800, c = document.createElement('canvas'); c.width = W; c.height = H;
    var g = c.getContext('2d');
    var r = Math.max(W / img.naturalWidth, H / img.naturalHeight), w = img.naturalWidth * r, h = img.naturalHeight * r;
    g.drawImage(img, (W - w) / 2, (H - h) / 2, w, h);
    var top = g.createLinearGradient(0, 0, 0, 190); top.addColorStop(0, 'rgba(6,36,36,.55)'); top.addColorStop(1, 'rgba(6,36,36,0)');
    g.fillStyle = top; g.fillRect(0, 0, W, 190);
    var bot = g.createLinearGradient(0, 470, 0, H); bot.addColorStop(0, 'rgba(6,36,36,0)'); bot.addColorStop(1, 'rgba(6,36,36,.9)');
    g.fillStyle = bot; g.fillRect(0, 470, W, H - 470);
    var fam = '"Plus Jakarta Sans", system-ui, sans-serif';
    g.textBaseline = 'alphabetic';
            var size = 66; g.fillStyle = '#fff';
    do { g.font = '700 ' + size + 'px ' + fam; size -= 2; } while (g.measureText(s.name).width > W - 72 && size > 28);
    g.fillText(s.name, 36, 928);
    return c;
  }

  function initCarousel() {
    var root = document.getElementById('zc');
    if (!root) return;
    var slides = JSON.parse(document.getElementById('zc-data').textContent), n = slides.length;
    var canvas = root.querySelector('.zc-canvas');
    var elK = root.querySelector('.zc-k'), elT = root.querySelector('.zc-t'), elC = root.querySelector('.zc-c'), elL = root.querySelector('.zc-link');
    var elCount = root.querySelector('.zc-count'), elBar = root.querySelector('.zc-bar > span');
    var gl = canvas.getContext('webgl', { premultipliedAlpha: true, antialias: true, alpha: true });
    if (!gl) { root.classList.add('nogl'); return; }

    function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; }
    var prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG)); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) { root.classList.add('nogl'); return; }
    gl.useProgram(prog);
    var segX = 36, segY = 12, mesh = [];
    for (var y = 0; y < segY; y++) for (var x = 0; x < segX; x++) {
      var x0 = x / segX, x1 = (x + 1) / segX, y0 = y / segY, y1 = (y + 1) / segY;
      mesh.push(x0, y0, x1, y0, x0, y1, x0, y1, x1, y0, x1, y1);
    }
    mesh = new Float32Array(mesh);
    var buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, mesh, gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(prog, 'aPos'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var u = {};
    ['uRes', 'uSize', 'uX', 'uBend', 'uVel', 'uIntro', 'uTex', 'uAspect', 'uReady', 'uLift'].forEach(function (k) { u[k] = gl.getUniformLocation(prog, k); });
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);

    var disposed = false;
    var tex = slides.map(function (s) {
      var t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([10, 54, 54, 255]));
      [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(function (p) { gl.texParameteri(gl.TEXTURE_2D, p[0], p[1]); });
      var entry = { t: t, ready: false, img: null };
      var im = new Image(); im.decoding = 'async';
      im.onload = function () { entry.img = im; upload(entry, s); };
      im.src = s.card;
      return entry;
    });
    function upload(entry, s) {
      if (disposed) return;
      var go = function () {
        if (disposed) return;
        gl.bindTexture(gl.TEXTURE_2D, entry.t);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, makeCard(entry.img, s));
        entry.ready = true; kick();
      };
      if (document.fonts && document.fonts.load) document.fonts.load('700 64px "Plus Jakarta Sans"').then(go, go); else go();
    }

    var W = 1, H = 1, dpr = 1, cw = 1, ch = 1, gap = 1, bend = 0.55;
    var pos = 0, vel = 0, target = 0, intro = reduce.matches ? 1 : 0, introStart = -1;
    var dragging = false, dragX = 0, dragPos = 0, lastX = 0, lastT = 0, flick = 0, startX = 0, startT = 0;
    var raf = 0, last = 0, visible = true, current = 0;

    function setCopy(i) {
      var s = slides[i];
      elK.textContent = ''; elT.textContent = s.name; elC.textContent = s.caption; elL.href = s.href;
      elL.setAttribute('aria-label', 'Découvrir la zone ' + s.name);
      elCount.innerHTML = pad2(i + 1) + ' <i>/ ' + pad2(n) + '</i>'; elBar.style.transform = 'scaleX(' + (i + 1) / n + ')';
      var box = root.querySelector('.zc-copy'); box.classList.remove('zc-anim'); void box.offsetWidth; if (!reduce.matches) box.classList.add('zc-anim');
    }
    setCopy(0);

    function resize(w, h) {
      W = Math.max(1, w); H = Math.max(1, h); dpr = Math.min(2, window.devicePixelRatio || 1);
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      var sz = cardSize(W, H); cw = sz[0]; ch = sz[1]; gap = cw * 0.14; gl.viewport(0, 0, canvas.width, canvas.height); kick();
    }
    function draw() {
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      gl.uniform2f(u.uRes, W, H); gl.uniform2f(u.uSize, cw, ch); gl.uniform1f(u.uBend, bend);
      gl.uniform1f(u.uVel, reduce.matches ? 0 : Math.max(-1, Math.min(1, vel * 0.12)));
      gl.uniform1f(u.uLift, W < 640 ? -0.02 : -0.05);
      var step = cw + gap;
      for (var i = 0; i < n; i++) {
        var d = offsetOf(i, pos, n), x = d * step;
        if (Math.abs(x) > W * 0.5 + step * 1.5) continue;
        var t = Math.max(0, Math.min(1, (intro - Math.abs(d) * 0.12) / 0.6)), e = 1 - Math.pow(1 - t, 3);
        gl.bindTexture(gl.TEXTURE_2D, tex[i].t);
        gl.uniform1f(u.uX, x); gl.uniform1f(u.uIntro, e); gl.uniform1f(u.uAspect, 0.8); gl.uniform1f(u.uReady, tex[i].ready ? 1 : 0);
        gl.drawArrays(gl.TRIANGLES, 0, mesh.length / 2);
      }
    }
    function frame(now) {
      raf = 0;
      var dt = last ? Math.min(0.05, (now - last) / 1000) : 1 / 60; last = now;
      if (intro < 1) { if (introStart < 0) introStart = now; intro = Math.min(1.5, (now - introStart) / 1100); if (intro >= 1.5) intro = 1; }
      if (!dragging) { if (reduce.matches) { pos = target; vel = 0; } else { var r = springStep(pos, vel, target, dt); pos = r[0]; vel = r[1]; } }
      var idx = wrap(Math.round(pos), n);
      if (idx !== current) { current = idx; setCopy(idx); }
      draw();
      var settled = !dragging && Math.abs(target - pos) < 0.0005 && Math.abs(vel) < 0.001 && (intro >= 1 || reduce.matches);
      if (settled) { pos = target; draw(); last = 0; } else if (visible) raf = requestAnimationFrame(frame);
    }
    function kick() { if (!raf && visible && !disposed) raf = requestAnimationFrame(frame); }
    function go(dir) { target = Math.round(target) + dir; kick(); }

    function onDown(e) {
      if (e.button !== 0) return;
      dragging = true; dragX = lastX = startX = e.clientX; lastT = startT = e.timeStamp; dragPos = pos; flick = 0;
      canvas.setPointerCapture(e.pointerId); kick();
    }
    function onMove(e) {
      if (!dragging) return;
      var step = cw + gap, p = dragPos - (e.clientX - dragX) / step, dts = Math.max(1, e.timeStamp - lastT) / 1000;
      flick = flick * 0.6 + (-(e.clientX - lastX) / step / dts) * 0.4; vel = flick; lastX = e.clientX; lastT = e.timeStamp; pos = p; kick();
    }
    function onUp(e) {
      if (!dragging) return;
      dragging = false;
      var tap = Math.abs(e.clientX - startX) < 6 && (e.timeStamp - startT) < 500;
      if (tap) {
        // un tap sur une carte : la carte centrale ouvre le département, une carte latérale vient au centre
        var rect = canvas.getBoundingClientRect(), cx = e.clientX - rect.left - W / 2, step = cw + gap, best = 0, bestD = 1e9;
        for (var i = 0; i < n; i++) { var d = offsetOf(i, pos, n), dist = Math.abs(cx - d * step); if (dist < bestD) { bestD = dist; best = d; } }
        if (bestD < cw * 0.6) {
          if (Math.abs(best) < 0.5) { window.location.href = slides[wrap(Math.round(pos), n)].href; return; }
          target = Math.round(pos) + Math.round(best); vel = 0; kick(); return;
        }
      }
      target = restFor(pos, flick); vel = flick; kick();
    }
    canvas.addEventListener('pointerdown', onDown); canvas.addEventListener('pointermove', onMove);
    canvas.addEventListener('pointerup', onUp); canvas.addEventListener('pointercancel', onUp);
    root.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') go(1); else if (e.key === 'ArrowLeft') go(-1);
      else if (e.key === 'Enter' && e.target === root) window.location.href = slides[wrap(Math.round(pos), n)].href; else return;
      e.preventDefault();
    });
    root.querySelector('.zc-prev').addEventListener('click', function () { go(-1); });
    root.querySelector('.zc-next').addEventListener('click', function () { go(1); });
    var ro = new ResizeObserver(function (en) { var r = en[0].contentRect; resize(r.width, r.height); }); ro.observe(root);
    var io = new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (visible) kick(); }); io.observe(root);
    // Retour arrière : le navigateur peut remettre la page telle quelle (cache avant/arrière). On ne « jette » donc le carrousel
    // que si la page est vraiment quittée, et on le relance quand la page réapparaît.
    window.addEventListener('pagehide', function (e) {
      if (raf) { cancelAnimationFrame(raf); raf = 0; }
      dragging = false;
      if (!e.persisted) disposed = true;
    });
    window.addEventListener('pageshow', function (e) {
      // Page remise telle quelle par le navigateur (retour arrière) : le plus fiable est de la recharger,
      // ce qui repart sur un carrousel neuf (le contexte WebGL peut avoir été perdu entre-temps).
      if (e.persisted) window.location.reload();
    });
    canvas.addEventListener('webglcontextlost', function (ev) { ev.preventDefault(); if (document.visibilityState === 'visible') window.location.reload(); });
  }

  document.addEventListener('DOMContentLoaded', function () {
    if (history.scrollRestoration) history.scrollRestoration = 'manual';
    initNav(); initReveal(); initHero(); initCarousel();
  });
})();
