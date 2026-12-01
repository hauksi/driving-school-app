/* Ökupróf – æfingapróf
 * Einfalt, farsímavænt vefapp: spurningar, umferðarmerki og stigagjöf.
 * Engin ytri hjálparforrit – keyrir beint úr index.html.
 */
(function () {
  'use strict';

  /* ------------------------------------------------------------------ *
   * Gögn
   * ------------------------------------------------------------------ */
  var QDATA = window.OKUPROF_QUESTIONS || {};
  var SDATA = window.OKUPROF_SIGNS || {};
  var QUESTIONS = Array.isArray(QDATA.spurningar) ? QDATA.spurningar : [];
  var SIGNS = Array.isArray(SDATA.faerslur) ? SDATA.faerslur : [];

  var CATEGORIES = [];
  QUESTIONS.forEach(function (q) {
    if (CATEGORIES.indexOf(q.flokkur) === -1) CATEGORIES.push(q.flokkur);
  });
  CATEGORIES.sort(function (a, b) { return a.localeCompare(b, 'is'); });

  var SIGN_BY_ID = {};
  SIGNS.forEach(function (s) { SIGN_BY_ID[s.id] = s; });

  var SIGN_CATEGORIES = [];
  SIGNS.forEach(function (s) {
    if (SIGN_CATEGORIES.indexOf(s.flokkur) === -1) SIGN_CATEGORIES.push(s.flokkur);
  });
  SIGN_CATEGORIES.sort(function (a, b) { return a.localeCompare(b, 'is'); });

  /* ------------------------------------------------------------------ *
   * Stillingar / geymsla
   * ------------------------------------------------------------------ */
  var LS_SESSION = 'okuprof.session.v1';
  var LS_STATS = 'okuprof.stats.v1';
  var LS_SETTINGS = 'okuprof.settings.v1';

  var DEFAULT_SETTINGS = { count: 30, timeLimitMin: 45, passPct: 80, shuffleOptions: true };

  function store(key, value) {
    try {
      if (value === undefined) {
        var raw = window.localStorage.getItem(key);
        return raw ? JSON.parse(raw) : null;
      }
      window.localStorage.setItem(key, JSON.stringify(value));
      return value;
    } catch (e) {
      return null; /* t.d. lokaður gagnageymsla í einkastillingu */
    }
  }
  function drop(key) { try { window.localStorage.removeItem(key); } catch (e) {} }

  function loadSettings() {
    var s = store(LS_SETTINGS) || {};
    var out = {};
    Object.keys(DEFAULT_SETTINGS).forEach(function (k) {
      out[k] = (s[k] === undefined || s[k] === null) ? DEFAULT_SETTINGS[k] : s[k];
    });
    return out;
  }
  function saveSettings(s) { store(LS_SETTINGS, s); }

  function emptyStats() { return { attempts: [], cat: {} }; }
  function loadStats() {
    var s = store(LS_STATS);
    if (!s || typeof s !== 'object') return emptyStats();
    if (!Array.isArray(s.attempts)) s.attempts = [];
    if (!s.cat || typeof s.cat !== 'object') s.cat = {};
    return s;
  }

  /* ------------------------------------------------------------------ *
   * Hjálparföll
   * ------------------------------------------------------------------ */
  function esc(v) {
    return String(v === undefined || v === null ? '' : v)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function shuffle(a) {
    var arr = a.slice();
    for (var i = arr.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = arr[i]; arr[i] = arr[j]; arr[j] = t;
    }
    return arr;
  }
  function clamp(n, lo, hi) { return Math.max(lo, Math.min(hi, n)); }
  function pct(part, whole) { return whole > 0 ? Math.round((part / whole) * 100) : 0; }

  function fmtTime(sec) {
    sec = Math.max(0, Math.floor(sec));
    var m = Math.floor(sec / 60), s = sec % 60;
    return m + ':' + (s < 10 ? '0' : '') + s;
  }

  /* Velur n spurningar; dreifing milli flokka í hlutfalli við bankann. */
  function sampleQuestions(pool, n) {
    n = clamp(n, 1, pool.length);
    var byCat = {};
    pool.forEach(function (q) {
      (byCat[q.flokkur] = byCat[q.flokkur] || []).push(q);
    });
    var keys = Object.keys(byCat);
    var chosen = [], leftover = [];
    keys.forEach(function (k) {
      var quota = Math.round((byCat[k].length / pool.length) * n);
      var picked = shuffle(byCat[k]).slice(0, quota);
      chosen = chosen.concat(picked);
      leftover = leftover.concat(byCat[k].filter(function (q) { return picked.indexOf(q) === -1; }));
    });
    if (chosen.length > n) chosen = shuffle(chosen).slice(0, n);
    else if (chosen.length < n) chosen = chosen.concat(shuffle(leftover).slice(0, n - chosen.length));
    return shuffle(chosen);
  }

  /* Býr til keyrsluútgáfu af spurningu (valkostum blandað ef við á). */
  function prepareQuestion(q, doShuffle) {
    var opts = q.valkostir.map(function (t, i) { return { text: t, correct: i === q['rétturIndex'] }; });
    if (doShuffle) opts = shuffle(opts);
    return {
      id: q.id,
      flokkur: q.flokkur,
      spurning: q.spurning,
      skýring: q['skýring'],
      heimild: q.heimild,
      merkiId: q.merkiId || null,
      opts: opts,
      correctIndex: opts.findIndex(function (o) { return o.correct; })
    };
  }

  /* ------------------------------------------------------------------ *
   * Merkjateikning (skýringarmynd, ekki opinbert merki)
   * ------------------------------------------------------------------ */
  function signShape(flokkur) {
    switch (flokkur) {
      case 'Viðvörunarmerki': return { shape: 'tri', fill: '#f2c200', stroke: '#c0272d', ink: '#111' };
      case 'Bannmerki': return { shape: 'circle', fill: '#ffffff', stroke: '#c0272d', ink: '#111' };
      case 'Boðmerki': return { shape: 'circle', fill: '#0b57a4', stroke: '#0b57a4', ink: '#fff' };
      case 'Forgangsmerki': return { shape: 'diamond', fill: '#f2c200', stroke: '#111', ink: '#111' };
      case 'Sérreglumerki': return { shape: 'rect', fill: '#0b57a4', stroke: '#0b57a4', ink: '#fff' };
      case 'Vegvísar og þjónustumerki': return { shape: 'rect', fill: '#0b57a4', stroke: '#0b57a4', ink: '#fff' };
      case 'Upplýsingamerki': return { shape: 'rect', fill: '#1c7ed6', stroke: '#1c7ed6', ink: '#fff' };
      case 'Undirmerki': return { shape: 'rect', fill: '#ffffff', stroke: '#111', ink: '#111' };
      case 'Yfirborðsmerkingar': return { shape: 'rect', fill: '#f2c200', stroke: '#111', ink: '#111' };
      default: return { shape: 'rect', fill: '#e9edf4', stroke: '#5a6b85', ink: '#111' };
    }
  }

  function signGlyph(sign) {
    var st = signShape(sign.flokkur);
    var stroke = st.stroke;
    var label = esc(sign.heiti);
    var body;
    if (st.shape === 'tri') {
      body = '<polygon points="36,8 66,62 6,62" fill="' + st.fill + '" stroke="' + stroke + '" stroke-width="5" stroke-linejoin="round"/>';
    } else if (st.shape === 'circle') {
      body = '<circle cx="36" cy="36" r="28" fill="' + st.fill + '" stroke="' + stroke + '" stroke-width="6"/>';
    } else if (st.shape === 'diamond') {
      body = '<polygon points="36,6 66,36 36,66 6,36" fill="' + st.fill + '" stroke="' + stroke + '" stroke-width="4" stroke-linejoin="round"/>';
    } else {
      body = '<rect x="8" y="12" width="56" height="48" rx="6" fill="' + st.fill + '" stroke="' + stroke + '" stroke-width="4"/>';
    }
    var code = esc(sign.id);
    return '<svg class="sign-glyph" viewBox="0 0 72 72" role="img" aria-label="Skýringarmynd af merki: ' + label + '">' +
      body +
      '<text x="36" y="41" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="700" fill="' + st.ink + '">' + code + '</text>' +
      '</svg>';
  }

  function signCard(sign) {
    return '<div class="sign-card">' + signGlyph(sign) +
      '<div class="sign-body"><h4>' + esc(sign.id) + ' – ' + esc(sign.heiti) + '</h4>' +
      '<div class="muted">' + esc(sign.flokkur) + '</div>' +
      '<dl><dt>Lýsing</dt><dd>' + esc(sign.lysing) + '</dd>' +
      '<dt>Merking</dt><dd>' + esc(sign.merking) + '</dd>' +
      (sign.daemi ? '<dt>Dæmi</dt><dd>' + esc(sign.daemi) + '</dd>' : '') +
      '</dl></div></div>';
  }

  /* ------------------------------------------------------------------ *
   * Ástand
   * ------------------------------------------------------------------ */
  var NAV = [
    { id: 'home', label: 'Forsíða' },
    { id: 'signs', label: 'Merkjaskrá' },
    { id: 'signquiz', label: 'Merkjakvíz' },
    { id: 'progress', label: 'Framvinda' }
  ];

  var state = {
    screen: 'home',
    settings: loadSettings(),
    session: null,
    signFilter: { q: '', flokkur: '' },
    signQuiz: null,
    lastResults: null,
    timerId: null,
    draft: null
  };

  var app = document.getElementById('app');
  var live = document.getElementById('live');
  var nav = document.getElementById('mainNav');

  function announce(msg) {
    if (!live) return;
    live.textContent = '';
    window.setTimeout(function () { live.textContent = msg; }, 30);
  }

  function go(screen) {
    stopTimer();
    state.screen = screen;
    render();
    window.scrollTo(0, 0);
  }

  function render() {
    renderNav();
    var html = '';
    switch (state.screen) {
      case 'quiz': html = viewQuiz(); break;
      case 'results': html = viewResults(); break;
      case 'signs': html = viewSigns(); break;
      case 'signquiz': html = viewSignQuiz(); break;
      case 'progress': html = viewProgress(); break;
      default: html = viewHome();
    }
    app.innerHTML = html;
    if (state.screen === 'quiz') startTimer();
  }

  function renderNav() {
    var inQuiz = state.screen === 'quiz';
    nav.innerHTML = NAV.map(function (n) {
      var cur = state.screen === n.id || (n.id === 'home' && inQuiz);
      return '<button type="button" data-action="nav" data-screen="' + n.id + '"' +
        (cur ? ' aria-current="page"' : '') + '>' + esc(n.label) + '</button>';
    }).join('');
  }

  /* ------------------------------------------------------------------ *
   * Forsíða
   * ------------------------------------------------------------------ */
  function viewHome() {
    var s = state.settings;
    var nq = QUESTIONS.length, ns = SIGNS.length;
    var h = '';

    h += '<h1>Æfingapróf fyrir bóklegt ökupróf</h1>';
    h += '<p class="lead">Þjálfaðu þig fyrir bóklegt ökupróf (B-réttindi). ' +
      esc(nq) + ' spurningar í ' + esc(CATEGORIES.length) + ' flokkum og ' + esc(ns) +
      ' umferðarmerki og reglur. Svör fá strax skýringu og þú sérð hvaða flokkar standa þig verst.</p>';

    if (!nq) {
      h += '<div class="notice"><strong>Engin gögn fundust.</strong> Spurningabankinn hleðst ekki. ' +
        'Keyrðu <code>python3 build_data.py</code> í þessari möppu til að búa til <code>data/questions.js</code>.</div>';
      return h;
    }

    h += '<div class="card">';
    h += '<h2>Fullt próf</h2>';
    h += '<p class="muted">Settu saman próf úr öllum flokkum, í hlutfalli við vægi þeirra í bankanum.</p>';
    h += '<div class="row"><button class="btn" type="button" data-action="start-exam">Byrja fullt próf (' + esc(s.count) + ' spurningar)</button></div>';
    h += '<p class="hint">Núverandi stilling: ' + esc(s.count) + ' spurningar, ' +
      (s.timeLimitMin > 0 ? esc(s.timeLimitMin) + ' mínútur' : 'engin tímatakmörk') +
      ', ' + esc(s.passPct) + '% til að standast.</p>';
    h += '</div>';

    h += '<div class="card"><h2>Stillingar prófs</h2><form id="settingsForm">';
    h += '<div class="field"><label for="setCount">Fjöldi spurninga</label>' +
      '<input type="number" id="setCount" name="count" min="1" max="' + esc(nq) + '" step="1" value="' + esc(s.count) + '">' +
      '<span class="hint">Hversu margar spurningar prófið inniheldur (1–' + esc(nq) + ').</span></div>';
    h += '<div class="field"><label for="setTime">Tímatakmörk (mínútur)</label>' +
      '<input type="number" id="setTime" name="timeLimitMin" min="0" max="240" step="1" value="' + esc(s.timeLimitMin) + '">' +
      '<span class="hint">0 = engin tímatakmörk. Raunprófið er 45 mínútur fyrir 50 spurningar.</span></div>';
    h += '<div class="field"><label for="setPass">Stigamark til að standast (%)</label>' +
      '<input type="number" id="setPass" name="passPct" min="1" max="100" step="1" value="' + esc(s.passPct) + '">' +
      '<span class="hint">Raunprófið krefst 90% (45 af 50).</span></div>';
    h += '<div class="field check"><input type="checkbox" id="setShuffle" name="shuffleOptions"' + (s.shuffleOptions ? ' checked' : '') + '>' +
      '<label for="setShuffle">Stokka valkosti í hverri spurningu (mælt með).</label></div>';
    h += '<button class="btn secondary" type="submit">Vista stillingar</button>';
    h += '</form></div>';

    h += '<div class="card"><h2>Æfa einn flokk</h2>';
    h += '<p class="muted">Veldu flokk til að æfa aðeins spurningar úr honum.</p>';
    h += '<ul class="review-list">';
    CATEGORIES.forEach(function (c) {
      var n = QUESTIONS.filter(function (q) { return q.flokkur === c; }).length;
      h += '<li class="row between" style="align-items:center;gap:10px">' +
        '<span>' + esc(c) + ' <span class="muted">(' + n + ' spurningar)</span></span>' +
        '<button class="btn small secondary" type="button" data-action="start-category" data-cat="' + esc(c) + '">Æfa</button>' +
        '</li>';
    });
    h += '</ul></div>';

    h += '<div class="card"><h2>Aukahlutir</h2><div class="row">' +
      '<button class="btn ghost" type="button" data-action="nav" data-screen="signs">Merkjaskrá (' + esc(ns) + ')</button>' +
      '<button class="btn ghost" type="button" data-action="nav" data-screen="signquiz">Merkjakvíz</button>' +
      '<button class="btn ghost" type="button" data-action="nav" data-screen="progress">Framvinda</button>' +
      '</div></div>';

    return h;
  }

  /* ------------------------------------------------------------------ *
   * Spurningaskjár
   * ------------------------------------------------------------------ */
  function viewQuiz() {
    var s = state.session;
    if (!s) return viewHome();
    var q = s.questions[s.index];
    var ans = s.answers[s.index];
    var answered = !!ans;
    var total = s.questions.length;
    var h = '';

    h += '<div class="quiz-top">';
    h += '<div><span class="pill">Spurning ' + (s.index + 1) + ' af ' + total + '</span> ' +
      '<span class="pill cat">' + esc(q.flokkur) + '</span></div>';
    h += '<div class="row" style="gap:8px;align-items:center">';
    if (s.endsAt) h += '<span class="timer" id="timer" aria-label="Tími eftir">–:––</span>';
    h += '<button class="btn ghost small" type="button" data-action="quit-quiz">Hætta</button></div>';
    h += '</div>';

    h += '<div class="progress" role="progressbar" aria-valuemin="0" aria-valuemax="' + total +
      '" aria-valuenow="' + (s.index + 1) + '" aria-label="Framvinda í prófi"><span style="width:' +
      Math.round(((s.index + 1) / total) * 100) + '%"></span></div>';

    h += '<div class="card">';
    h += '<p class="question-text">' + esc(q.spurning) + '</p>';
    h += '<ul class="options">';
    q.opts.forEach(function (o, i) {
      var cls = 'opt', mark = '';
      if (answered) {
        if (i === q.correctIndex) { cls += ' correct'; mark = '<span class="mark" aria-hidden="true">Rétt</span>'; }
        else if (i === ans.chosen) { cls += ' wrong'; mark = '<span class="mark" aria-hidden="true">Rangt</span>'; }
      }
      h += '<li><button type="button" class="' + cls + '" data-action="answer" data-opt="' + i + '"' +
        (answered ? ' disabled' : '') + ' aria-pressed="' + (answered && i === ans.chosen ? 'true' : 'false') + '">' +
        '<span class="key" aria-hidden="true">' + (i + 1) + '</span>' +
        '<span class="opt-text">' + esc(o.text) + '</span>' + mark + '</button></li>';
    });
    h += '</ul>';

    if (answered) {
      var okCls = ans.correct ? 'ok' : 'bad';
      var verdict = ans.correct ? 'Rétt svar!' : 'Rangt svar.';
      h += '<div class="feedback ' + okCls + '" id="feedback" tabindex="-1">';
      h += '<div class="verdict">' + verdict + '</div>';
      if (!ans.correct) {
        h += '<p class="ans">Rétta svarið er: <strong>' + esc(q.opts[q.correctIndex].text) + '</strong></p>';
      }
      h += '<p class="explain">' + esc(q.skýring) + '</p>';
      if (q.heimild) h += '<p class="source">Heimild: ' + esc(q.heimild) + '</p>';
      if (q.merkiId && SIGN_BY_ID[q.merkiId]) h += signCard(SIGN_BY_ID[q.merkiId]);
      h += '</div>';
      h += '<div class="row" style="margin-top:14px">' +
        '<button class="btn" type="button" id="nextBtn" data-action="next">' +
        (s.index + 1 < total ? 'Næsta spurning' : 'Ljúka prófi og sjá niðurstöðu') + '</button></div>';
    } else {
      h += '<p class="hint">Veldu svar. Þú færð strax skýringu. Flýtileiðir: ýttu á 1–' + q.opts.length + ' fyrir valkost.</p>';
    }
    h += '</div>';
    return h;
  }

  function answerCurrent(optIndex) {
    var s = state.session;
    if (!s) return;
    var q = s.questions[s.index];
    if (s.answers[s.index]) return;
    if (optIndex < 0 || optIndex >= q.opts.length) return;
    var correct = optIndex === q.correctIndex;
    s.answers[s.index] = { chosen: optIndex, correct: correct, text: q.opts[optIndex].text };
    saveSession();
    render();
    announce(correct ? 'Rétt svar.' : 'Rangt svar. Rétta svarið er: ' + q.opts[q.correctIndex].text);
    var btn = document.getElementById('nextBtn');
    if (btn && btn.focus) { try { btn.focus({ preventScroll: true }); } catch (e) { btn.focus(); } }
  }

  function nextQuestion() {
    var s = state.session;
    if (!s) return;
    if (!s.answers[s.index]) { announce('Svaraðu spurningunni fyrst.'); return; }
    if (s.index + 1 < s.questions.length) {
      s.index++;
      saveSession();
      render();
      announce('Spurning ' + (s.index + 1) + ' af ' + s.questions.length);
    } else {
      finishSession(false);
    }
  }

  function quitQuiz() {
    var s = state.session;
    var done = s ? s.answers.filter(Boolean).length : 0;
    var msg = done > 0
      ? 'Hætta í prófinu? Framvinda þessa prófs verður ekki vistuð (en heildartölur í Framvindu haldast).'
      : 'Hætta í prófinu?';
    if (!window.confirm(msg)) return;
    state.session = null;
    drop(LS_SESSION);
    go('home');
  }

  /* ------------------------------------------------------------------ *
   * Klára próf og niðurstöður
   * ------------------------------------------------------------------ */
  function finishSession(expired) {
    var s = state.session;
    if (!s) return;
    stopTimer();
    var total = s.questions.length;
    var correct = 0;
    var byCat = {};
    s.questions.forEach(function (q, i) {
      var a = s.answers[i];
      if (!byCat[q.flokkur]) byCat[q.flokkur] = { correct: 0, total: 0 };
      byCat[q.flokkur].total++;
      if (a && a.correct) { correct++; byCat[q.flokkur].correct++; }
    });
    var p = pct(correct, total);
    var passed = p >= s.passPct;

    var weak = Object.keys(byCat).filter(function (c) {
      return pct(byCat[c].correct, byCat[c].total) < s.passPct;
    }).sort(function (a, b) {
      return pct(byCat[a].correct, byCat[a].total) - pct(byCat[b].correct, byCat[b].total);
    });

    state.lastResults = {
      mode: s.mode, total: total, correct: correct, pct: p, passed: passed,
      passPct: s.passPct, expired: !!expired, byCat: byCat, weak: weak,
      questions: s.questions, answers: s.answers,
      categories: s.categories, elapsedSec: Math.round((Date.now() - s.startedAt) / 1000)
    };
    saveAttempt(state.lastResults);
    state.session = null;
    drop(LS_SESSION);
    go('results');
  }

  function saveAttempt(r) {
    var stats = loadStats();
    stats.attempts.unshift({
      ts: Date.now(), mode: r.mode, total: r.total, correct: r.correct,
      pct: r.pct, passed: r.passed, categories: r.categories || null
    });
    stats.attempts = stats.attempts.slice(0, 50);
    Object.keys(r.byCat).forEach(function (c) {
      var e = stats.cat[c] || (stats.cat[c] = { correct: 0, total: 0 });
      e.correct += r.byCat[c].correct;
      e.total += r.byCat[c].total;
    });
    store(LS_STATS, stats);
  }

  function viewResults() {
    var r = state.lastResults;
    if (!r) return viewHome();
    var h = '';
    h += '<div class="card score-hero ' + (r.passed ? 'pass' : 'fail') + '">';
    h += '<div class="big">' + r.correct + '/' + r.total + '</div>';
    h += '<div class="pct">' + r.pct + '% rétt</div>';
    h += '<div class="verdict">' + (r.passed ? 'Staðist próf' : 'Náði ekki stigamarki') + '</div>';
    h += '<p class="muted" style="margin-top:8px">Stigamark: ' + r.passPct + '% · Tími: ' + fmtTime(r.elapsedSec) + '</p>';
    if (r.expired) h += '<p class="muted">Tíminn rann út – ósvaraðar spurningar teljast rangar.</p>';
    h += '</div>';

    h += '<div class="card"><h2>Niðurstaða eftir flokkum</h2>';
    h += '<table><caption class="sr-only">Niðurstaða eftir flokkum</caption><thead><tr>' +
      '<th scope="col">Flokkur</th><th scope="col" class="num">Rétt</th><th scope="col" class="num">Hlutfall</th></tr></thead><tbody>';
    Object.keys(r.byCat).sort(function (a, b) {
      return pct(r.byCat[a].correct, r.byCat[a].total) - pct(r.byCat[b].correct, r.byCat[b].total);
    }).forEach(function (c) {
      var v = r.byCat[c];
      var pc = pct(v.correct, v.total);
      var isWeak = pc < r.passPct;
      h += '<tr' + (isWeak ? ' class="weak"' : '') + '><td>' + esc(c) +
        '<div class="bar"><span class="' + (isWeak ? 'low' : '') + '" style="width:' + pc + '%"></span></div></td>' +
        '<td class="num">' + v.correct + '/' + v.total + '</td><td class="num">' + pc + '%</td></tr>';
    });
    h += '</tbody></table>';

    if (r.weak.length) {
      h += '<p style="margin-top:14px">Veikustu flokkar: <strong>' + r.weak.map(esc).join(', ') + '</strong></p>';
      h += '<div class="row"><button class="btn" type="button" data-action="retry-weak">Æfa veiku flokkana (' +
        r.weak.length + ')</button></div>';
    } else {
      h += '<p style="margin-top:14px">Enginn flokkur undir stigamarki – vel gert.</p>';
    }
    h += '</div>';

    h += '<div class="card"><h2>Yfirferð svara</h2><ul class="review-list">';
    r.questions.forEach(function (q, i) {
      var a = r.answers[i];
      var ok = a && a.correct;
      h += '<li><h3>' + (i + 1) + '. ' + esc(q.spurning) + '</h3>';
      h += '<p class="ans">' + (ok ? '<span class="yes">Rétt:</span> ' : '<span class="no">Rangt:</span> ') +
        esc(a ? a.text : 'Ósvarað') +
        (ok ? '' : '<br><span class="yes">Rétta svarið:</span> ' + esc(q.opts[q.correctIndex].text)) + '</p>';
      h += '<p class="muted">' + esc(q.skýring) + '</p>';
      if (q.heimild) h += '<p class="source muted">Heimild: ' + esc(q.heimild) + '</p>';
      if (q.merkiId && SIGN_BY_ID[q.merkiId]) h += signCard(SIGN_BY_ID[q.merkiId]);
      h += '</li>';
    });
    h += '</ul></div>';

    h += '<div class="row"><button class="btn" type="button" data-action="start-exam">Nýtt próf</button>' +
      '<button class="btn secondary" type="button" data-action="nav" data-screen="home">Á forsíðu</button></div>';
    return h;
  }

  function retryWeak() {
    var r = state.lastResults;
    if (!r || !r.weak.length) return;
    var pool = QUESTIONS.filter(function (q) { return r.weak.indexOf(q.flokkur) !== -1; });
    if (!pool.length) { announce('Engar spurningar í veiku flokkunum.'); return; }
    var count = clamp(r.total, 5, pool.length);
    startSession({ mode: 'practice', categories: r.weak, count: count, timeLimitMin: 0, passPct: r.passPct });
  }

  /* ------------------------------------------------------------------ *
   * Seta saman og hefja próf
   * ------------------------------------------------------------------ */
  function startSession(cfg) {
    var pool = QUESTIONS.slice();
    if (cfg.categories && cfg.categories.length) {
      pool = pool.filter(function (q) { return cfg.categories.indexOf(q.flokkur) !== -1; });
    }
    if (!pool.length) { announce('Engar spurningar í valda flokkum.'); return; }
    var count = clamp(cfg.count || pool.length, 1, pool.length);
    var picked = sampleQuestions(pool, count);
    var doShuffle = cfg.shuffleOptions !== undefined ? cfg.shuffleOptions : state.settings.shuffleOptions;
    var tlm = cfg.timeLimitMin !== undefined ? cfg.timeLimitMin : state.settings.timeLimitMin;
    var now = Date.now();
    state.session = {
      mode: cfg.mode || 'exam',
      categories: cfg.categories || null,
      passPct: cfg.passPct !== undefined ? cfg.passPct : state.settings.passPct,
      questions: picked.map(function (q) { return prepareQuestion(q, doShuffle); }),
      answers: picked.map(function () { return null; }),
      index: 0,
      startedAt: now,
      endsAt: tlm > 0 ? now + tlm * 60000 : null
    };
    saveSession();
    go('quiz');
    announce('Próf hafið. ' + count + ' spurningar.');
  }

  function saveSession() { if (state.session) store(LS_SESSION, state.session); }

  /* ------------------------------------------------------------------ *
   * Tími
   * ------------------------------------------------------------------ */
  function stopTimer() {
    if (state.timerId) { window.clearInterval(state.timerId); state.timerId = null; }
  }
  function startTimer() {
    stopTimer();
    var s = state.session;
    if (!s || !s.endsAt) return;
    var el = document.getElementById('timer');
    function tick() {
      var left = Math.round((s.endsAt - Date.now()) / 1000);
      var e = document.getElementById('timer') || el;
      if (e) {
        e.textContent = fmtTime(left);
        e.classList.toggle('low', left <= 60);
      }
      if (left <= 0) {
        stopTimer();
        announce('Tíminn er upp. Prófinu lýkur.');
        finishSession(true);
      }
    }
    tick();
    state.timerId = window.setInterval(tick, 1000);
  }

  /* ------------------------------------------------------------------ *
   * Merkjaskrá
   * ------------------------------------------------------------------ */
  function viewSigns() {
    var f = state.signFilter;
    var h = '';
    h += '<h1>Merkjaskrá</h1>';
    h += '<p class="lead">' + SIGNS.length + ' umferðarmerki, merkingar og reglur með skýringum. ' +
      'Teikningarnar eru einfaldar skýringarmyndir, ekki hönnun opinberu merkjanna.</p>';
    h += '<div class="card"><div class="filters">';
    h += '<div><label for="signSearch">Leita</label><input type="search" id="signSearch" value="' + esc(f.q) + '" placeholder="t.d. beygja, hraði, forgangur"></div>';
    h += '<div><label for="signCat">Flokkur</label><select id="signCat"><option value="">Allir flokkar</option>' +
      SIGN_CATEGORIES.map(function (c) {
        return '<option value="' + esc(c) + '"' + (f.flokkur === c ? ' selected' : '') + '>' + esc(c) + '</option>';
      }).join('') + '</select></div>';
    h += '</div><p class="muted" id="signCount">' + filteredSigns().length + ' færslur</p></div>';
    h += '<div id="signResults">' + signResultsHtml() + '</div>';
    return h;
  }

  function filteredSigns() {
    var f = state.signFilter;
    var q = f.q.trim().toLowerCase();
    return SIGNS.filter(function (s) {
      if (f.flokkur && s.flokkur !== f.flokkur) return false;
      if (!q) return true;
      return (s.id + ' ' + s.heiti + ' ' + s.lysing + ' ' + s.merking + ' ' + (s.daemi || '')).toLowerCase().indexOf(q) !== -1;
    });
  }

  function signResultsHtml() {
    var list = filteredSigns();
    if (!list.length) {
      return '<div class="notice"><strong>Ekkert fannst.</strong> Prófaðu aðra leit eða annan flokk.</div>';
    }
    return '<ul class="sign-list">' + list.map(function (s) {
      return '<li class="card tight">' + signCard(s) + '</li>';
    }).join('') + '</ul>';
  }

  function refreshSignResults() {
    var res = document.getElementById('signResults');
    var cnt = document.getElementById('signCount');
    if (res) res.innerHTML = signResultsHtml();
    if (cnt) cnt.textContent = filteredSigns().length + ' færslur';
  }

  /* ------------------------------------------------------------------ *
   * Merkjakvíz (aukah lutur)
   * ------------------------------------------------------------------ */
  function buildSignQuiz(n) {
    var pool = SIGNS.filter(function (s) { return s.heiti && s.lysing; });
    n = clamp(n || 10, 1, pool.length);
    var picked = shuffle(pool).slice(0, n);
    var items = picked.map(function (s) {
      var sameCat = SIGNS.filter(function (o) { return o.id !== s.id && o.flokkur === s.flokkur; });
      var others = shuffle(sameCat.length >= 3 ? sameCat : SIGNS.filter(function (o) { return o.id !== s.id; })).slice(0, 3);
      var opts = shuffle([s].concat(others)).map(function (o) {
        return { text: o.heiti, id: o.id, correct: o.id === s.id };
      });
      return {
        id: s.id, flokkur: s.flokkur, prompt: s.lysing,
        opts: opts, correctIndex: opts.findIndex(function (o) { return o.correct; }),
        merking: s.merking, heimild: s.heimild, sign: s
      };
    });
    return { items: items, answers: items.map(function () { return null; }), index: 0 };
  }

  function viewSignQuiz() {
    if (!SIGNS.length) return '<div class="notice"><strong>Engin merki fundust.</strong></div>';
    if (!state.signQuiz) state.signQuiz = buildSignQuiz(10);
    var z = state.signQuiz;
    var it = z.items[z.index];
    var ans = z.answers[z.index];
    var answered = !!ans;
    var total = z.items.length;
    var h = '';

    h += '<h1>Merkjakvíz</h1>';
    h += '<p class="lead">Lesiðu lýsinguna og veldu rétta merkið.</p>';
    h += '<div class="quiz-top"><div><span class="pill">Merki ' + (z.index + 1) + ' af ' + total + '</span> ' +
      '<span class="pill cat">' + esc(it.flokkur) + '</span></div>' +
      '<button class="btn ghost small" type="button" data-action="signquiz-restart">Byrja upp á nýtt</button></div>';
    h += '<div class="progress" role="progressbar" aria-valuemin="0" aria-valuemax="' + total +
      '" aria-valuenow="' + (z.index + 1) + '" aria-label="Framvinda í merkjakvíz"><span style="width:' +
      Math.round(((z.index + 1) / total) * 100) + '%"></span></div>';

    h += '<div class="card">';
    h += '<p class="question-text">Hvaða merki passar við þessa lýsingu?</p>';
    h += '<p>' + esc(it.prompt) + '</p>';
    h += '<ul class="options">';
    it.opts.forEach(function (o, i) {
      var cls = 'opt', mark = '';
      if (answered) {
        if (i === it.correctIndex) { cls += ' correct'; mark = '<span class="mark" aria-hidden="true">Rétt</span>'; }
        else if (i === ans.chosen) { cls += ' wrong'; mark = '<span class="mark" aria-hidden="true">Rangt</span>'; }
      }
      h += '<li><button type="button" class="' + cls + '" data-action="signquiz-answer" data-opt="' + i + '"' +
        (answered ? ' disabled' : '') + '><span class="key" aria-hidden="true">' + (i + 1) + '</span>' +
        '<span class="opt-text">' + esc(o.text) + '</span>' + mark + '</button></li>';
    });
    h += '</ul>';

    if (answered) {
      h += '<div class="feedback ' + (ans.correct ? 'ok' : 'bad') + '" id="feedback" tabindex="-1">' +
        '<div class="verdict">' + (ans.correct ? 'Rétt!' : 'Rangt. Rétta merkið er ' + esc(it.sign.id) + '.') + '</div>' +
        '<p class="explain">' + esc(it.merking) + '</p>';
      if (it.heimild) h += '<p class="source">Heimild: ' + esc(it.heimild) + '</p>';
      h += signCard(it.sign);
      h += '</div>';
      h += '<div class="row" style="margin-top:14px"><button class="btn" type="button" id="nextBtn" data-action="signquiz-next">' +
        (z.index + 1 < total ? 'Næsta merki' : 'Sjá stöðu') + '</button></div>';
    } else {
      h += '<p class="hint">Ýttu á 1–' + it.opts.length + ' til að velja.</p>';
    }
    h += '</div>';

    if (z.index + 1 >= total && z.answers.every(Boolean)) {
      var c = z.answers.filter(function (a) { return a.correct; }).length;
      h += '<div class="card score-hero ' + (c === total ? 'pass' : '') + '">' +
        '<div class="big">' + c + '/' + total + '</div><div class="pct">rétt í merkjakvíz</div></div>';
    }
    return h;
  }

  function signQuizAnswer(i) {
    var z = state.signQuiz;
    if (!z || z.answers[z.index]) return;
    var it = z.items[z.index];
    if (i < 0 || i >= it.opts.length) return;
    z.answers[z.index] = { chosen: i, correct: i === it.correctIndex };
    render();
    announce(z.answers[z.index].correct ? 'Rétt.' : 'Rangt. Rétta merkið er ' + it.sign.id + '.');
    var b = document.getElementById('nextBtn');
    if (b && b.focus) { try { b.focus({ preventScroll: true }); } catch (e) { b.focus(); } }
  }

  function signQuizNext() {
    var z = state.signQuiz;
    if (!z) return;
    if (z.index + 1 < z.items.length) { z.index++; render(); }
  }

  /* ------------------------------------------------------------------ *
   * Framvinda
   * ------------------------------------------------------------------ */
  function viewProgress() {
    var st = loadStats();
    var h = '';
    var totC = 0, totT = 0;
    Object.keys(st.cat).forEach(function (c) { totC += st.cat[c].correct; totT += st.cat[c].total; });

    h += '<h1>Framvinda</h1>';
    if (!st.attempts.length) {
      h += '<div class="card"><p>Engin próf skráð enn. Þegar þú klárar próf birtist hér yfirlit yfir árangur.</p>' +
        '<div class="row"><button class="btn" type="button" data-action="start-exam">Byrja próf</button></div></div>';
      return h;
    }

    h += '<div class="card"><h2>Heildarárangur</h2>';
    h += '<p><strong>' + totC + '/' + totT + '</strong> rétt svör í öllum prófum (' + pct(totC, totT) + '%). ' +
      st.attempts.length + ' próf skráð.</p>';
    h += '<table><caption class="sr-only">Árangur eftir flokkum</caption><thead><tr>' +
      '<th scope="col">Flokkur</th><th scope="col" class="num">Rétt</th><th scope="col" class="num">Hlutfall</th></tr></thead><tbody>';
    Object.keys(st.cat).sort(function (a, b) {
      return pct(st.cat[a].correct, st.cat[a].total) - pct(st.cat[b].correct, st.cat[b].total);
    }).forEach(function (c) {
      var v = st.cat[c], pc = pct(v.correct, v.total);
      h += '<tr><td>' + esc(c) + '<div class="bar"><span class="' + (pc < 70 ? 'low' : '') +
        '" style="width:' + pc + '%"></span></div></td><td class="num">' + v.correct + '/' + v.total +
        '</td><td class="num">' + pc + '%</td></tr>';
    });
    h += '</tbody></table></div>';

    h += '<div class="card"><h2>Seinustu próf</h2><ul class="review-list">';
    st.attempts.slice(0, 10).forEach(function (a) {
      var d = new Date(a.ts);
      h += '<li class="row between"><span>' + d.toLocaleString('is-IS') + ' · ' +
        (a.mode === 'practice' ? 'Æfing' : 'Fullt próf') + '</span>' +
        '<span><strong>' + a.correct + '/' + a.total + '</strong> (' + a.pct + '%) ' +
        (a.passed ? '<span class="ans"><span class="yes">staðist</span></span>' : '<span class="ans"><span class="no">ekki staðist</span></span>') +
        '</span></li>';
    });
    h += '</ul>';
    h += '<div class="row" style="margin-top:14px"><button class="btn secondary small" type="button" data-action="clear-stats">Hreinsa tölur</button></div>';
    h += '</div>';
    return h;
  }

  /* ------------------------------------------------------------------ *
   * Atburðir
   * ------------------------------------------------------------------ */
  function readSettingsForm(form) {
    var s = state.settings;
    s.count = clamp(parseInt(form.count.value, 10) || DEFAULT_SETTINGS.count, 1, QUESTIONS.length || 1);
    var t = parseInt(form.timeLimitMin.value, 10);
    s.timeLimitMin = isNaN(t) ? 0 : clamp(t, 0, 240);
    var p = parseInt(form.passPct.value, 10);
    s.passPct = isNaN(p) ? DEFAULT_SETTINGS.passPct : clamp(p, 1, 100);
    s.shuffleOptions = !!form.shuffleOptions.checked;
    saveSettings(s);
  }

  /* Atburðum er veitt á skjalið því valmyndarhnappar liggja utan #app. */
  document.addEventListener('click', function (ev) {
    var el = ev.target && ev.target.closest ? ev.target.closest('[data-action]') : null;
    if (!el) return;
    var a = el.getAttribute('data-action');
    if (a === 'nav') {
      if (state.screen === 'quiz' && state.session && !window.confirm('Hætta í prófinu og fara annað?')) return;
      if (state.screen === 'quiz') { state.session = null; drop(LS_SESSION); }
      go(el.getAttribute('data-screen'));
    } else if (a === 'start-exam') {
      startSession({ mode: 'exam', categories: null, count: state.settings.count });
    } else if (a === 'start-category') {
      var cat = el.getAttribute('data-cat');
      var n = QUESTIONS.filter(function (q) { return q.flokkur === cat; }).length;
      startSession({ mode: 'practice', categories: [cat], count: Math.min(n, Math.max(5, state.settings.count)), timeLimitMin: 0 });
    } else if (a === 'answer') {
      answerCurrent(parseInt(el.getAttribute('data-opt'), 10));
    } else if (a === 'next') {
      nextQuestion();
    } else if (a === 'quit-quiz') {
      quitQuiz();
    } else if (a === 'retry-weak') {
      retryWeak();
    } else if (a === 'signquiz-answer') {
      signQuizAnswer(parseInt(el.getAttribute('data-opt'), 10));
    } else if (a === 'signquiz-next') {
      signQuizNext();
    } else if (a === 'signquiz-restart') {
      state.signQuiz = buildSignQuiz(10); render();
    } else if (a === 'clear-stats') {
      if (window.confirm('Hreinsa allar vistaðar tölur um framvindu?')) { store(LS_STATS, emptyStats()); render(); }
    }
  });

  app.addEventListener('submit', function (ev) {
    if (ev.target && ev.target.id === 'settingsForm') {
      ev.preventDefault();
      readSettingsForm(ev.target);
      render();
      announce('Stillingar vistaðar.');
    }
  });

  app.addEventListener('input', function (ev) {
    if (ev.target.id === 'signSearch') {
      state.signFilter.q = ev.target.value;
      refreshSignResults();
    }
  });

  app.addEventListener('change', function (ev) {
    if (ev.target.id === 'signCat') {
      state.signFilter.flokkur = ev.target.value;
      render();
    }
  });

  document.getElementById('brandBtn').addEventListener('click', function () {
    if (state.screen === 'quiz' && state.session && !window.confirm('Hætta í prófinu og fara á forsíðu?')) return;
    if (state.screen === 'quiz') { state.session = null; drop(LS_SESSION); }
    go('home');
  });

  document.addEventListener('keydown', function (ev) {
    if (ev.metaKey || ev.ctrlKey || ev.altKey) return;
    var tag = (ev.target && ev.target.tagName) || '';
    if (tag === 'INPUT' || tag === 'SELECT' || tag === 'TEXTAREA') return;
    if (ev.key >= '1' && ev.key <= '9') {
      var i = parseInt(ev.key, 10) - 1;
      if (state.screen === 'quiz' && state.session && !state.session.answers[state.session.index]) {
        if (i < state.session.questions[state.session.index].opts.length) { ev.preventDefault(); answerCurrent(i); }
      } else if (state.screen === 'signquiz' && state.signQuiz && !state.signQuiz.answers[state.signQuiz.index]) {
        if (i < state.signQuiz.items[state.signQuiz.index].opts.length) { ev.preventDefault(); signQuizAnswer(i); }
      }
    }
  });

  /* ------------------------------------------------------------------ *
   * Upphaf
   * ------------------------------------------------------------------ */
  function init() {
    var meta = document.getElementById('footerMeta');
    if (meta) {
      meta.textContent = 'Útgáfa ' + (QDATA.utgafa || '–') + ' · ' + QUESTIONS.length +
        ' spurningar · ' + SIGNS.length + ' merki og reglur · gögn geymd í localStorage á tækinu þínu.';
    }
    var saved = store(LS_SESSION);
    if (saved && Array.isArray(saved.questions) && saved.questions.length && saved.answers && saved.index < saved.questions.length) {
      if (saved.endsAt && saved.endsAt < Date.now()) {
        state.session = saved;
        finishSession(true);
        return;
      }
      state.session = saved;
      state.screen = 'quiz';
      render();
      announce('Próf endurheimt. Spurning ' + (saved.index + 1) + ' af ' + saved.questions.length + '.');
      return;
    }
    drop(LS_SESSION);
    render();
  }

  init();
})();
