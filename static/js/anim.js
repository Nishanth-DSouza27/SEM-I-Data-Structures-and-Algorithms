/* ============================================================================
   EventAura - Phase 2 animation engine (vanilla JS, no libraries)
   JavaScript here only REPLAYS what the Python data structures already decided
   (tree shape, search path, BFS/DFS events). It never re-implements the DSA.
   ============================================================================ */
window.EAAnim = (function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var STATES = ['idle', 'wait', 'cur', 'done', 'found', 'bad'];

  function sv(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }

  /* ---------- stage: svg + controls + log + queue/stack strip ---------- */
  function mount(rootId) {
    var root = document.getElementById(rootId);
    if (!root) return null;
    root.innerHTML =
      '<div class="ea-bar"><div class="ea-btns"></div>' +
      '<label class="ea-speed">Speed <select class="ea-spd">' +
      '<option value="1.7">0.5x</option><option value="1" selected>1x</option>' +
      '<option value="0.5">2x</option><option value="0.25">4x</option></select></label></div>' +
      '<div class="ea-stage"><svg class="ea-svg" role="img" aria-label="Animated structure diagram"></svg></div>' +
      '<div class="ea-info"><span class="ea-slabel"></span><div class="ea-strip"></div></div>' +
      '<div class="ea-log" aria-live="polite"></div><div class="ea-out"></div>';
    var q = function (s) { return root.querySelector(s); };
    var S = { root: root, svg: q('.ea-svg'), run: 0, mult: 1, nodes: {}, edges: {}, pos: {}, sm: {}, tmp: [], pk: null };

    q('.ea-spd').onchange = function (e) { S.mult = parseFloat(e.target.value); };
    S.ok = function (t) { return t === S.run; };
    S.sleep = function (ms) { return new Promise(function (r) { setTimeout(r, ms * S.mult * (reduce ? 0.4 : 1)); }); };
    S.btn = function (label, fn, alt) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'ea-btn' + (alt ? ' alt' : ''); b.textContent = label; b.onclick = fn;
      q('.ea-btns').appendChild(b);
    };
    S.log = function (t) { q('.ea-log').textContent = t || ''; };
    S.label = function (t) { q('.ea-slabel').textContent = t || ''; };
    S.strip = function (arr, topLast) {
      var s = q('.ea-strip'); s.innerHTML = '';
      if (!arr || !arr.length) { s.innerHTML = '<span class="ea-chip ea-empty">empty</span>'; return; }
      arr.forEach(function (v, i) {
        var c = document.createElement('span');
        c.className = 'ea-chip' + (topLast && i === arr.length - 1 ? ' ea-top' : '');
        c.textContent = v; s.appendChild(c);
      });
    };
    S.out = function (label, arr) {
      var o = q('.ea-out'); o.innerHTML = '';
      if (!arr || !arr.length) return;
      var b = document.createElement('strong'); b.textContent = label; o.appendChild(b);
      arr.forEach(function (v, i) {
        var c = document.createElement('span'); c.className = 'ea-chip ea-outchip'; c.textContent = v; o.appendChild(c);
        if (i < arr.length - 1) { var a = document.createElement('span'); a.className = 'ea-arrow'; a.textContent = '\u2192'; o.appendChild(a); }
      });
    };
    S.clearTmp = function () {
      S.tmp.forEach(function (e) { if (e.parentNode) e.parentNode.removeChild(e); });
      S.tmp = [];
      if (S.pk) S.pk.style.opacity = 0;
    };

    S.draw = function (L) {
      S.svg.innerHTML = ''; S.nodes = {}; S.edges = {}; S.pos = {}; S.sm = {}; S.tmp = [];
      S.svg.setAttribute('viewBox', '0 0 ' + L.W + ' ' + L.H);
      S.svg.style.minWidth = Math.round(L.W * 0.85) + 'px';
      var defs = sv('defs', {}, S.svg);
      var mk = sv('marker', { id: 'ea-arr-' + rootId, viewBox: '0 0 10 10', refX: '8', refY: '5', markerWidth: '7', markerHeight: '7', orient: 'auto' }, defs);
      sv('path', { d: 'M0 0L10 5L0 10z', 'class': 'ea-arrowhead' }, mk);
      var eg = sv('g', {}, S.svg);
      S.pk = sv('circle', { r: 7, cx: -50, cy: -50, 'class': 'ea-packet' }, S.svg); /* under the nodes so labels stay readable */
      var ng = sv('g', {}, S.svg);
      L.nodes.forEach(function (n) { S.pos[n.id] = n; });
      L.edges.forEach(function (e) {
        var a = S.pos[e.a], b = S.pos[e.b], x2 = b.x, y2 = b.y;
        if (e.arrow) { var dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1; x2 = b.x - dx / d * (b.r + 6); y2 = b.y - dy / d * (b.r + 6); }
        var ln = sv('line', { x1: a.x, y1: a.y, x2: x2, y2: y2, pathLength: 1, 'class': 'ea-edge' }, eg);
        if (e.arrow) ln.setAttribute('marker-end', 'url(#ea-arr-' + rootId + ')');
        S.edges[e.a + '>' + e.b] = ln; if (!e.arrow) S.edges[e.b + '>' + e.a] = ln;
        if (e.label) {
          var t = sv('text', { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 - 6, 'text-anchor': 'middle', 'class': 'ea-elabel' }, eg);
          t.textContent = e.label; ln._lab = t;
        }
      });
      L.nodes.forEach(function (n) {
        var g = sv('g', { 'class': 'ea-node ea-idle', transform: 'translate(' + n.x + ' ' + n.y + ')' }, ng);
        if (n.w) sv('rect', { x: -n.w / 2, y: -17, width: n.w, height: 34, rx: 17, 'class': 'ea-shape' }, g);
        else sv('circle', { r: n.r, 'class': 'ea-shape' }, g);
        var t = sv('text', { y: 5, 'text-anchor': 'middle', 'class': 'ea-ntext' }, g); t.textContent = n.label;
        if (n.under) { var u = sv('text', { y: n.r + 16, 'text-anchor': 'middle', 'class': 'ea-under' }, g); u.textContent = n.under; }
        if (n.sub) { var ti = sv('title', {}, g); ti.textContent = n.sub; }
        S.nodes[n.id] = g; S.sm[n.id] = 'idle';
      });
    };

    S.st = function (id, c) {
      var g = S.nodes[id]; if (!g) return;
      STATES.forEach(function (s) { g.classList.remove('ea-' + s); });
      g.classList.add('ea-' + c); S.sm[id] = c;
    };
    S.hide = function (id) { if (S.nodes[id]) S.nodes[id].style.opacity = 0; };
    S.show = function (id) {
      var g = S.nodes[id]; if (!g) return;
      g.style.opacity = 1; g.classList.remove('ea-pop'); void g.getBoundingClientRect(); g.classList.add('ea-pop');
    };
    S.edge = function (a, b) { return S.edges[a + '>' + b] || S.edges[b + '>' + a]; };
    S.edgeOn = function (a, b, on, cls) { var e = S.edge(a, b); if (e) e.classList.toggle(cls || 'ea-on', !!on); };
    S.hideEdge = function (a, b) { var e = S.edge(a, b); if (e) { e.style.opacity = 0; if (e._lab) e._lab.style.opacity = 0; } };
    S.showEdge = function (a, b) {
      var e = S.edge(a, b); if (!e) return;
      e.style.opacity = 1; if (e._lab) e._lab.style.opacity = 1;
      e.classList.remove('ea-draw'); void e.getBoundingClientRect(); e.classList.add('ea-draw');
    };
    S.at = function (id) { var p = S.pos[id]; S.pk.setAttribute('cx', p.x); S.pk.setAttribute('cy', p.y); S.pk.style.opacity = 1; };
    S.move = function (a, b, ms, el) {
      return new Promise(function (res) {
        var t = S.run, A = S.pos[a], B = S.pos[b]; el = el || S.pk;
        if (!A || !B) { res(); return; }
        el.style.opacity = 1;
        var d = reduce ? 0 : ms * S.mult;
        if (d <= 0) { el.setAttribute('cx', B.x); el.setAttribute('cy', B.y); res(); return; }
        var t0 = performance.now();
        (function f(now) {
          var k = Math.max(0, Math.min(1, (now - t0) / d)), e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
          el.setAttribute('cx', A.x + (B.x - A.x) * e); el.setAttribute('cy', A.y + (B.y - A.y) * e);
          if (k < 1 && t === S.run) requestAnimationFrame(f); else res();
        })(t0);
      });
    };
    S.ping = function (a, b, ms) {
      var A = S.pos[a]; if (!A) return Promise.resolve();
      var p = sv('circle', { r: 5, cx: A.x, cy: A.y, 'class': 'ea-ping' }, S.svg); S.tmp.push(p);
      return S.move(a, b, ms, p).then(function () { if (p.parentNode) p.parentNode.removeChild(p); });
    };
    S.ghost = function (x, y) {
      var g = sv('g', { 'class': 'ea-node ea-bad', transform: 'translate(' + x + ' ' + y + ')' }, S.svg);
      sv('circle', { r: 20, 'class': 'ea-shape ea-ghost' }, g);
      var t = sv('text', { y: 5, 'text-anchor': 'middle', 'class': 'ea-ntext' }, g); t.textContent = '\u2205';
      S.tmp.push(g); S.pos.ghost = { x: x, y: y, r: 20 };
    };
    S.begin = function () { S.run++; S.clearTmp(); return S.run; };
    S.reset = function () {
      var t = S.begin();
      S.log(''); S.label(''); S.strip(null); S.out('');
      Object.keys(S.nodes).forEach(function (id) { S.st(id, 'idle'); S.nodes[id].style.opacity = 1; });
      Object.keys(S.edges).forEach(function (k) {
        var e = S.edges[k]; e.style.opacity = 1; if (e._lab) e._lab.style.opacity = 1;
        e.classList.remove('ea-on', 'ea-tree', 'ea-draw');
      });
      return t;
    };
    /* Keep the page where the user is. If the animation is off-screen, show a small
       clickable hint instead of jumping the page. */
    S.focus = function () {
      try {
        var r = root.getBoundingClientRect(), vh = window.innerHeight || 700;
        if (r.bottom > 0 && r.top < vh) return;               /* already visible */
        var old = document.querySelector('.ea-toast'); if (old) old.remove();
        var t = document.createElement('div'); t.className = 'ea-toast';
        t.textContent = 'Animation ready - click to watch';
        t.onclick = function () { root.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); t.remove(); };
        document.body.appendChild(t);
        setTimeout(function () { if (t.parentNode) t.remove(); }, 6000);
      } catch (e) {}
    };
    return S;
  }

  /* ---------- layouts (geometry only) ---------- */
  function layoutTree(root, idOf, labelOf, subOf, shape, dx, dy, sides) {
    var nodes = [], edges = [], parent = {}, side = {}, i = 0, maxD = 0, maxW = 0;
    (function walk(n, d, p, s) {
      if (!n) return;
      walk(n.left, d + 1, n, 'L');
      var id = idOf(n), label = labelOf(n), w = shape === 'pill' ? Math.max(90, label.length * 7.6 + 30) : 0;
      maxW = Math.max(maxW, w || 44);
      nodes.push({ id: id, label: label, sub: subOf(n), idx: i++, d: d, w: w, r: shape === 'pill' ? 17 : 22 });
      if (d > maxD) maxD = d;
      if (p) { parent[id] = idOf(p); side[id] = s; edges.push({ a: idOf(p), b: id, label: sides[s] }); }
      walk(n.right, d + 1, n, 'R');
    })(root, 0, null, '');
    var pad = maxW / 2 + 24;
    nodes.forEach(function (n) { n.x = pad + n.idx * dx; n.y = 34 + n.d * dy; });
    return { nodes: nodes, edges: edges, parent: parent, side: side, root: idOf(root), W: pad * 2 + (i - 1) * dx, H: 34 + maxD * dy + 90 };
  }

  function layoutGraph(g) {
    var n = g.nodes.length, W = Math.max(720, n * 72), H = Math.max(400, n * 36);
    var rx = (W - 190) / 2, ry = (H - 130) / 2;
    var nodes = g.nodes.map(function (nd, i) {
      var a = -Math.PI / 2 + i * 2 * Math.PI / n;
      return { id: nd.id, label: nd.id.charAt(0).toUpperCase(), under: nd.id, sub: nd.category,
               x: W / 2 + rx * Math.cos(a), y: H / 2 - 10 + ry * Math.sin(a), r: 17 };
    });
    var have = {}, seen = {}, edges = [];
    g.edges.forEach(function (e) { have[e.a + '>' + e.b] = 1; });
    g.edges.forEach(function (e) {
      var k = [e.a, e.b].sort().join('|'), lab = e.d + ' km';
      if (have[e.b + '>' + e.a]) { if (seen[k]) return; seen[k] = 1; edges.push({ a: e.a, b: e.b, label: lab }); }
      else edges.push({ a: e.a, b: e.b, label: lab, arrow: true });
    });
    return { nodes: nodes, edges: edges, W: W, H: H };
  }

  /* path between two tree nodes by walking up to the common ancestor and down */
  function pathBetween(a, b, parent) {
    var up = [], x = a;
    while (x) { up.push(x); x = parent[x]; }
    var inUp = {}; up.forEach(function (v) { inUp[v] = 1; });
    var down = [], y = b;
    while (y && !inUp[y]) { down.push(y); y = parent[y]; }
    return up.slice(0, up.indexOf(y) + 1).concat(down.reverse());
  }

  /* shared traversal visitor for the Binary Tree and the BST inorder display */
  async function walkOrder(S, L, order, title, rule) {
    var t = S.reset(), cur = L.root, seq = [];
    S.label(title + ' - ' + rule); S.at(cur);
    for (var k = 0; k < order.length; k++) {
      var id = order[k], path = pathBetween(cur, id, L.parent);
      for (var i = 1; i < path.length; i++) {
        S.edgeOn(path[i - 1], path[i], true);
        await S.move(path[i - 1], path[i], 450); if (!S.ok(t)) return;
        S.edgeOn(path[i - 1], path[i], false);
        if (i < path.length - 1 && S.sm[path[i]] === 'idle') S.st(path[i], 'wait');
      }
      S.st(id, 'cur'); seq.push(S.pos[id].label);
      S.log('Visit ' + S.pos[id].label); S.out(title + ' order:', seq);
      await S.sleep(500); if (!S.ok(t)) return;
      S.st(id, 'done'); cur = id;
    }
    S.log(title + ' complete: ' + seq.length + ' nodes visited.'); S.pk.style.opacity = 0;
  }

  /* ======================= PAGE 1: Binary Tree ======================= */
  function tree(o) {
    var S = mount('ea-stage'); if (!S) return;
    var L = layoutTree(o.tree, function (n) { return n.name; }, function (n) { return n.name; },
                       function (n) { return n.details; }, 'pill', 150, 84, { L: 'Left', R: 'Right' });
    S.draw(L);
    S.label('Press a traversal button to watch the visitor token move through the tree.');
    S.btn('Preorder', function () { walkOrder(S, L, o.orders.pre, 'Preorder', 'Root, Left, Right'); });
    S.btn('Inorder', function () { walkOrder(S, L, o.orders.ino, 'Inorder', 'Left, Root, Right'); });
    S.btn('Postorder', function () { walkOrder(S, L, o.orders.post, 'Postorder', 'Left, Right, Root'); });
    S.btn('Reset view', function () { S.reset(); S.label('Press a traversal button to watch the visitor token move through the tree.'); }, true);

    async function added(a) {
      var t = S.reset(); S.hide(a.name); S.hideEdge(a.parent, a.name);
      S.at(a.parent); S.st(a.parent, 'cur'); S.log('Adding "' + a.name + '" under "' + a.parent + '"...');
      await S.sleep(500); if (!S.ok(t)) return;
      await S.move(a.parent, a.name, 700); if (!S.ok(t)) return;
      S.showEdge(a.parent, a.name); S.show(a.name); S.st(a.name, 'found');
      S.log('"' + a.name + '" attached as the ' + (L.side[a.name] === 'L' ? 'LEFT' : 'RIGHT') + ' child of "' + a.parent + '".');
      await S.sleep(1100); if (!S.ok(t)) return;
      S.st(a.name, 'idle'); S.st(a.parent, 'idle'); S.pk.style.opacity = 0;
    }
    if (o.anim && o.anim.type === 'add') { setTimeout(function () { S.focus(); added(o.anim); }, 450); }
  }

  /* ======================= PAGE 2: Binary Search Tree ======================= */
  function bst(o) {
    var S = mount('ea-stage'); if (!S) return;
    if (!o.tree) { S.label('The tree is empty. Insert a booking to see it grow.'); return; }
    var sides = { L: '<', R: '>' };
    function lay(tr) {
      return layoutTree(tr, function (n) { return 'k' + n.key; }, function (n) { return String(n.key); },
                        function (n) { return '#' + n.key + ' ' + n.event_name + ' (' + n.client_name + ')'; }, 'circle', 70, 86, sides);
    }
    var L = lay(o.tree); S.draw(L);
    var hint = 'Search, insert or delete a booking and the token will travel down the real path.';
    S.label(hint);

    async function travel(t, LL, path, key, verb, extra) {
      S.at('k' + path[0]);
      for (var i = 0; i < path.length; i++) {
        var id = 'k' + path[i];
        if (i > 0) {
          S.edgeOn('k' + path[i - 1], id, true);
          await S.move('k' + path[i - 1], id, 600); if (!S.ok(t)) return false;
          S.edgeOn('k' + path[i - 1], id, false);
        }
        S.st(id, 'cur');
        var nxt = path[i + 1] !== undefined ? 'k' + path[i + 1] : (extra || null);
        if (nxt) S.log('Compare ' + key + ' with ' + path[i] + ' \u2192 go ' + (LL.side[nxt] === 'L' ? 'LEFT (smaller)' : 'RIGHT (larger)'));
        S.label(verb + ' #' + key + ' \u00B7 comparisons: ' + (i + 1));
        if (nxt) { await S.sleep(750); if (!S.ok(t)) return false; S.st(id, 'done'); }
      }
      return true;
    }

    async function search(s) {
      var t = S.reset(), ok = await travel(t, L, s.path, s.key, 'Searching'); if (!ok) return;
      var last = 'k' + s.path[s.path.length - 1];
      if (s.found) {
        S.st(last, 'found'); S.log(s.logs[s.path.length - 1] || 'Found.');
      } else {
        var p = S.pos[last], dir = s.key < s.path[s.path.length - 1] ? -1 : 1;
        S.log(s.logs[s.path.length - 1] || '');
        await S.sleep(600); if (!S.ok(t)) return;
        S.ghost(Math.max(24, Math.min(L.W - 24, p.x + dir * 45)), p.y + 66);
        await S.move(last, 'ghost', 600); if (!S.ok(t)) return;
        S.st(last, 'bad'); S.log(s.logs[s.path.length] || ('Booking #' + s.key + ' was not found.'));
      }
    }

    async function insert(a) {
      var t = S.reset(), id = 'k' + a.key, par = L.parent[id];
      S.hide(id); if (par) S.hideEdge(par, id);
      var ok = await travel(t, L, a.path.length > 1 ? a.path.slice(0, -1) : a.path, a.key, 'Inserting', a.path.length > 1 ? id : null);
      if (!ok) return;
      if (par) { await S.move(par, id, 600); if (!S.ok(t)) return; S.showEdge(par, id); }
      else S.at(id);
      S.show(id); S.st(id, 'found');
      S.log('Inserted #' + a.key + (par ? ' as the ' + (L.side[id] === 'L' ? 'LEFT' : 'RIGHT') + ' child of #' + par.slice(1) + '.' : ' as the root.'));
      await S.sleep(1100); if (!S.ok(t)) return;
      Object.keys(S.nodes).forEach(function (n) { S.st(n, 'idle'); }); S.pk.style.opacity = 0;
    }

    async function remove(a) {
      var oldL = lay(a.old_tree); S.draw(oldL);
      var t = S.reset(), id = 'k' + a.key;
      var ok = await travel(t, oldL, a.path, a.key, 'Deleting'); if (!ok) return;
      S.st(id, 'bad');
      var msg = { leaf: 'Leaf node: it is simply removed.',
                  one: 'One child: that child is linked up to take its place.',
                  two: 'Two children: replaced by its inorder successor #' + a.succ + '.' }[a.case];
      S.log(msg); await S.sleep(900); if (!S.ok(t)) return;
      if (a.case === 'two') { S.st('k' + a.succ, 'cur'); await S.sleep(900); if (!S.ok(t)) return; }
      S.hide(id); await S.sleep(600); if (!S.ok(t)) return;
      L = lay(o.tree); S.draw(L); S.begin();
      S.svg.classList.remove('ea-fadein'); void S.svg.getBoundingClientRect(); S.svg.classList.add('ea-fadein');
      S.label('Tree re-linked'); S.log('Booking #' + a.key + ' removed. The BST rule (left < node < right) still holds.');
    }

    S.btn('Animate Inorder', function () { walkOrder(S, L, o.inorder.map(function (k) { return 'k' + k; }), 'Inorder', 'sorted by Booking ID'); });
    var last = null;
    if (o.search) { last = function () { search(o.search); }; }
    else if (o.anim && o.anim.type === 'insert') { last = function () { L = lay(o.tree); S.draw(L); insert(o.anim); }; }
    else if (o.anim && o.anim.type === 'delete') { last = function () { remove(o.anim); }; }
    if (last) {
      S.btn('Replay last action', last);
      setTimeout(function () { S.focus(); last(); }, 450);
    }
    S.btn('Reset view', function () { L = lay(o.tree); S.draw(L); S.reset(); S.label(hint); }, true);
  }

  /* ======================= PAGE 3: Venue Graph (BFS / DFS) ======================= */
  function graph(o) {
    var S = mount('ea-stage'); if (!S) return;
    if (!o.graph.nodes.length) { S.label('The graph has no locations yet.'); return; }
    var L = layoutGraph(o.graph); S.draw(L);
    var hint = 'Choose a start location and BFS or DFS above, then run it to watch the traversal.';
    S.label(hint);
    var isB = o.kind === 'bfs';

    async function play() {
      var t = S.reset(), cur = null, order = [];
      var title = isB ? 'FIFO Queue (front \u2192 rear)' : 'LIFO Stack (bottom \u2192 top)';
      S.label(title);
      for (var i = 0; i < o.events.length; i++) {
        var ev = o.events[i]; if (!S.ok(t)) return;
        if (ev.k === 'add') {
          if (ev.from) { S.edgeOn(ev.from, ev.node, true); await S.ping(ev.from, ev.node, 420); S.edgeOn(ev.from, ev.node, false); if (!S.ok(t)) return; }
          if (S.sm[ev.node] === 'idle') S.st(ev.node, 'wait');
          S.strip(ev.frontier, !isB); S.log((isB ? 'Enqueue ' : 'Push ') + ev.node);
          await S.sleep(300);
        } else if (ev.k === 'visit') {
          if (cur) S.st(cur, 'done');
          if (!cur) S.at(ev.node);
          else if (isB) { await S.move(cur, ev.node, 600); }
          else {
            if (ev.from && ev.from !== cur) { S.log('Dead end \u2192 backtrack to ' + ev.from); await S.move(cur, ev.from, 550); if (!S.ok(t)) return; }
            await S.move(ev.from || cur, ev.node, 600);
          }
          if (!S.ok(t)) return;
          if (ev.from) S.edgeOn(ev.from, ev.node, true, 'ea-tree');
          S.st(ev.node, 'cur'); S.strip(ev.frontier, !isB);
          order.push(ev.node); S.out('Visit order:', order);
          S.log((isB ? 'Dequeue ' : 'Pop ') + ev.node + ' \u2192 visit it'); cur = ev.node;
          await S.sleep(600);
        } else {
          S.log('Pop ' + ev.node + ' \u2192 already visited, skip'); S.strip(ev.frontier, true); await S.sleep(350);
        }
      }
      if (cur) S.st(cur, 'done');
      S.log('Traversal complete: ' + order.length + ' locations reached.'); S.pk.style.opacity = 0;
    }

    async function added(a) {
      var t = S.reset();
      if (a.type === 'node') {
        S.hide(a.name); S.log('New location "' + a.name + '" added to the graph.'); await S.sleep(500); if (!S.ok(t)) return;
        S.show(a.name); S.st(a.name, 'found'); await S.sleep(1200); if (!S.ok(t)) return; S.st(a.name, 'idle');
      } else {
        S.hideEdge(a.u, a.v); S.st(a.u, 'cur'); S.st(a.v, 'wait');
        S.log('Connecting "' + a.u + '" and "' + a.v + '"...'); S.at(a.u);
        await S.sleep(400); if (!S.ok(t)) return;
        await S.move(a.u, a.v, 800); if (!S.ok(t)) return;
        S.showEdge(a.u, a.v); S.log('Route added between "' + a.u + '" and "' + a.v + '".');
        await S.sleep(1000); if (!S.ok(t)) return; S.st(a.u, 'idle'); S.st(a.v, 'idle'); S.pk.style.opacity = 0;
      }
    }

    if (o.events && o.events.length) {
      S.btn('Replay ' + (isB ? 'BFS' : 'DFS'), play);
      setTimeout(function () { S.focus(); play(); }, 450);
    }
    if (o.anim) setTimeout(function () { S.focus(); added(o.anim); }, 450);
    S.btn('Reset view', function () { S.reset(); S.label(hint); }, true);
  }

  return { tree: tree, bst: bst, graph: graph };
})();
