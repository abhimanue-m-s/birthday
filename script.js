/* =========================================================
   FOR YOU, MY LOVE — script.js
   ========================================================= */

/* ---------------------------------------------------------
   ✏️  CUSTOMISE EVERYTHING HERE
   Change the words, dates and photo paths below. Put your photos in
   assets/images/ and your song in assets/music/ using these file names
   (or change the paths to match your files). Missing photos show a
   pretty placeholder telling you which file to add.
   --------------------------------------------------------- */
const CONFIG = {
  herName: "Maalu",            // e.g. "Ananya"
  yourName: "Abhi",         // e.g. "Rahul"

  // The day your love story began (YYYY-MM-DD) — powers the "days together" counter
  relationshipStart: "2025-12-09",

  music: "assets/music/our-song.mp3",

  photos: {
    birthday: "assets/images/cartoon/her.svg",   // a beautiful photo of her
    couple:   "assets/images/cartoon/us.svg",    // a photo of you two, for the final surprise
  },

  // Your personal birthday message (blank line = new paragraph)
  personalNote:
    "Kuppu happiest birthday i love you more...\n\n" +
    "Maybe the moment you knew. Maybe a silly inside joke. Maybe just how proud of you I am. Whatever it is, say it in your words, because your words are the ones that matter most to her.",

  // Our story — one entry per chapter (tag = the little label under each title)
  chapters: [
    {
      title: "Halloween on Church Street",
      tag: "Where it all began",
      photo: "assets/images/cartoon/story-01-church-street.svg",
      text: "I had just lost my job, and I thought those were my last days in Bangalore. So I went to Church Street for one last Halloween night with friends. Some friends of friends joined us, and one of them was you. I thought the city was saying goodbye to me. It was actually giving me the best reason to stay.",
    },
    {
      title: "One Referral, One Crazy Mail",
      tag: "A week of little emails",
      photo: "assets/images/cartoon/story-02-mails.svg",
      text: "I asked you for a referral, and you sent it. The very next day I wrote you a slightly crazy mail, and you wrote back. For one whole week, our inboxes became our own little world. I've opened thousands of emails in my life, but yours were the only ones that made me smile like a fool.",
    },
    {
      title: "Tea, Luck and a Job Offer",
      tag: "You brought me luck",
      photo: "assets/images/cartoon/story-03-tea-shop.svg",
      text: "The next week we met again, over tea at a small tea shop. Soon after, I got a job offer, and the first thing I wanted to do was celebrate it with you and our friends. Maybe it was luck. I like to believe it was you.",
    },
    {
      title: "Games Till 3 AM in Madiwala",
      tag: "Nights that never wanted to end",
      photo: "assets/images/cartoon/story-04-madiwala-nights.svg",
      text: "Long nights in Madiwala, playing games with everyone until 3 in the morning, laughing at everything and nothing. Somewhere between the rounds and the silly jokes, I stopped watching the game and started watching you.",
    },
    {
      title: "Nandi Hills, in December",
      tag: "Above the clouds, beside you",
      photo: "assets/images/cartoon/story-05-nandi-hills.svg",
      text: "In December, just the two of us went to Nandi Hills. Standing above the clouds with you next to me, I knew something beautiful had started. Nobody said it out loud, but my heart already had.",
    },
    {
      title: "No Proposal, Just Knowing",
      tag: "Some things don't need words",
      photo: "assets/images/cartoon/story-06-no-proposal.svg",
      text: "We never proposed to each other. We didn't need to. It was there in every message, every phone call, every \"good morning\" and every \"reached home?\". We both just knew, and knowing was enough.",
    },
    {
      title: "Our Tea at 6 AM",
      tag: "Every morning, every evening",
      photo: "assets/images/cartoon/story-07-tea-at-6.svg",
      text: "Every morning at 6, tea together. When you came back from your night shift, we went for tea. When I finished office in the evening, we went for tea again. Hundreds of cups later, tea still tastes best when it's with you.",
    },
    {
      title: "Home, Since April",
      tag: "Two hearts, one home",
      photo: "assets/images/cartoon/story-08-our-home.svg",
      text: "In April, we started living together. \"See you tomorrow\" became \"good morning\" in the same home. Shared tea, shared plans, and a little place that finally feels like us.",
    },
    {
      title: "Wayanad, Ooty and Goa",
      tag: "Every road leads to you",
      photo: "assets/images/cartoon/story-09-trips.svg",
      text: "I took you to Wayanad, my hometown, and showed you where I come from. We wandered through the misty hills of Ooty, and laughed our way across Goa with our friends. Every place I've been with you has felt like home.",
    },
    {
      title: "Still Choosing Each Other",
      tag: "Today, tomorrow, always",
      photo: "assets/images/cartoon/story-10-still-choosing.svg",
      text: "From a Halloween night on Church Street to a home of our own, here we are. Still choosing each other. And if I had to choose again, I would choose you, every single time.",
    },
  ],

  // Love jar — each tap pulls out one of these notes (add as many as you like)
  loveNotes: [
    "You are my favourite notification, my favourite person, and my favourite place to be.",
    "On my worst days, just thinking of your smile makes everything feel lighter.",
    "I love the way you laugh at your own jokes before you even finish them.",
    "If I had a star for every time you made me smile, I'd have a whole sky.",
    "You make ordinary days feel like little celebrations.",
    "I still get butterflies when your name lights up my phone.",
    "Thank you for loving me even on the days I'm hard to love.",
    "My favourite place in the whole world is right next to you.",
    "You are the answer to every wish I never said out loud.",
    "Every love song makes sense now, because of you.",
    "I'm proud of you. Always. For everything you are and everything you do.",
    "Out of everyone in this world, my heart chose you, and it would choose you again.",
  ],

  // Reasons why I love you
  reasons: [
    { emoji: "😊", title: "Your beautiful smile",         text: "It's my favourite sight in the whole world — it fixes days I didn't even know were broken." },
    { emoji: "🤍", title: "The way you care about me",    text: "In a hundred little ways, every day, you make me feel looked after and loved." },
    { emoji: "😤", title: "Your cute little anger",       text: "Even when you're mad at me, you're adorable — and I fall for you a little more." },
    { emoji: "🫶", title: "The way you understand me",    text: "You hear the things I don't say, and somehow you always just know." },
    { emoji: "📞", title: "Your unexpected calls",        text: "One ring from you and my whole day lights up. Never stop calling." },
    { emoji: "🤭", title: "Your silly jokes",             text: "Even the terrible ones. Especially the terrible ones." },
    { emoji: "🌸", title: "The happiness you bring",      text: "My life is softer, brighter and so much happier since you walked into it." },
    { emoji: "🏡", title: "You feel like home",           text: "Wherever we are, being next to you is where I belong." },
    { emoji: "💖", title: "Simply because you are YOU",   text: "No reason needed. Just you — exactly as you are — is more than enough." },
  ],
};

/* =========================================================
   Below this line is the magic. No need to edit unless you want to.
   ========================================================= */
(() => {
  "use strict";

  const $  = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const isSmall = () => window.innerWidth < 700;
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const rand = (a, b) => a + Math.random() * (b - a);
  const esc = (str) => String(str).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const HEART = '<svg aria-hidden="true"><use href="#i-heart"/></svg>';

  /* ---------- Photo placeholders (for photos not added yet) ---------- */
  function placeholderFor(path) {
    const name = esc((path || "photo").split("/").pop());
    const svg =
      `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 500'>` +
      `<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#fde4ea'/><stop offset='1' stop-color='#e6dcf6'/></linearGradient></defs>` +
      `<rect width='400' height='500' fill='url(#g)'/>` +
      `<path transform='translate(160 180) scale(2.5)' fill='#e79ab0' opacity='.75' d='M23.6,0c-3.4,0-6.3,2.7-7.6,5.6C14.7,2.7,11.8,0,8.4,0C3.8,0,0,3.8,0,8.4c0,9.4,9.5,11.9,16,21.2c6.1-9.3,16-12.1,16-21.2C32,3.8,28.2,0,23.6,0z'/>` +
      `<text x='200' y='300' text-anchor='middle' font-family='Georgia,serif' font-style='italic' font-size='24' fill='#9e5a73'>add a photo</text>` +
      `<text x='200' y='330' text-anchor='middle' font-family='monospace' font-size='15' fill='#9e5a73'>${name}</text></svg>`;
    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  }
  document.addEventListener("error", (e) => {
    const img = e.target;
    if (img && img.tagName === "IMG" && !img.dataset.fallback) {
      img.dataset.fallback = "1";
      img.src = placeholderFor(img.dataset.path || img.getAttribute("src"));
    }
  }, true);
  function setSrc(img, src) {
    delete img.dataset.fallback;
    img.dataset.path = src;
    img.src = src;
  }

  /* ---------- Toast ---------- */
  const toastEl = $("#toast");
  let toastTimer;
  function toast(msg, ms = 3800) {
    toastEl.textContent = msg;
    toastEl.classList.add("is-shown");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("is-shown"), ms);
  }

  /* ---------- Apply config ---------- */
  function parseDate(str) {
    const [y, m, d] = String(str).split("-").map(Number);
    return new Date(y, (m || 1) - 1, d || 1);
  }
  const startDate = parseDate(CONFIG.relationshipStart);

  $$("[data-her-name]").forEach((el) => (el.textContent = CONFIG.herName));
  $$("[data-your-name]").forEach((el) => (el.textContent = CONFIG.yourName));
  $$("img[data-photo]").forEach((img) => setSrc(img, CONFIG.photos[img.dataset.photo]));
  $("#startDate").textContent = startDate.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  $("#personalNote").innerHTML = CONFIG.personalNote.split(/\n\s*\n/).map((p) => `<p>${esc(p.trim())}</p>`).join("");

  /* ---------- Render timeline ---------- */
  const WORDS = ["One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve"];
  $("#timeline").innerHTML = CONFIG.chapters.map((c, i) => `
    <li class="chapter">
      <span class="chapter__marker">${HEART}</span>
      <div class="chapter__media reveal ${i % 2 ? "reveal--right" : "reveal--left"}">
        <div class="chapter__photo"><img data-src="${esc(c.photo)}" alt="${esc(c.title)}" loading="lazy" decoding="async"></div>
      </div>
      <div class="chapter__body reveal" style="--delay:.15s">
        <p class="chapter__num">Chapter ${WORDS[i] || i + 1}</p>
        <h3 class="chapter__title">${esc(c.title)}</h3>
        <p class="chapter__date">${HEART}<span>${esc(c.tag)}</span></p>
        <p class="chapter__text">${esc(c.text)}</p>
      </div>
    </li>`).join("");

  /* ---------- Render reasons ---------- */
  $("#reasonsGrid").innerHTML = CONFIG.reasons.map((r, i) => `
    <button class="reason-card reveal" type="button" aria-pressed="false" style="--delay:${(i % 3) * 0.12}s"
      aria-label="Reason ${i + 1}. Tap to reveal">
      <span class="reason-card__face reason-card__front" aria-hidden="true">
        <span class="reason-card__no">No. ${i + 1}</span>
        ${HEART}
        <span class="reason-card__tap">Tap to open</span>
      </span>
      <span class="reason-card__face reason-card__back">
        <span class="reason-card__emoji" aria-hidden="true">${r.emoji || "❤️"}</span>
        <span class="reason-card__title">${esc(r.title)}</span>
        <span class="reason-card__text">${esc(r.text)}</span>
      </span>
    </button>`).join("");

  $$("img[data-src]").forEach((img) => setSrc(img, img.dataset.src));

  /* ---------- Split birthday title into letters ---------- */
  $$(".reveal-chars .split").forEach((el) => {
    const text = el.textContent;
    let c = 0;
    el.parentElement.setAttribute("aria-label", el.parentElement.textContent.trim());
    el.innerHTML = text.split(" ").map((w) =>
      `<span class="word" aria-hidden="true">${[...w].map((ch) => `<span class="char" style="--c:${c++}">${esc(ch)}</span>`).join("")}</span>`
    ).join(" ");
  });

  /* =========================================================
     CANVAS HELPERS
     ========================================================= */
  function heartPath(ctx, s) {
    ctx.beginPath();
    ctx.moveTo(0, -s * 0.3);
    ctx.bezierCurveTo(s * 0.5, -s * 0.9, s * 1.15, -s * 0.15, 0, s * 0.65);
    ctx.bezierCurveTo(-s * 1.15, -s * 0.15, -s * 0.5, -s * 0.9, 0, -s * 0.3);
    ctx.closePath();
  }
  /* Size a full-screen canvas to the box it is actually shown in (not
     window.innerWidth, which differs while zoomed or pinch-zoomed). */
  function canvasBox(canvas) {
    const r = canvas.getBoundingClientRect();
    return { w: Math.max(1, Math.round(r.width || window.innerWidth)), h: Math.max(1, Math.round(r.height || window.innerHeight)) };
  }
  function fitCanvas(canvas, ctx) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const { w, h } = canvasBox(canvas);
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    canvas._dpr = dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { w, h };
  }
  // True when the screen size or zoom changed since the canvas was last sized
  function canvasStale(canvas) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const { w, h } = canvasBox(canvas);
    return canvas._dpr !== dpr || canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr);
  }
  // Wipe every pixel, whatever the current transform is
  function wipe(canvas, ctx) {
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.restore();
  }

  /* =========================================================
     CONFETTI (bursts & rain)
     ========================================================= */
  const Confetti = (() => {
    const canvas = $("#confetti");
    const ctx = canvas.getContext("2d");
    const COLORS = ["#f6c1cc", "#e0486f", "#cdbdf0", "#d4af6a", "#fff3d6", "#b3193b", "#f48fb1", "#9d86d6"];
    let parts = [], raf = null, W = 0, H = 0;
    const resize = () => ({ w: W, h: H } = fitCanvas(canvas, ctx));
    resize();
    window.addEventListener("resize", resize);

    function make(x, y, vx, vy, opts = {}) {
      const r = Math.random();
      return {
        x, y, vx, vy,
        size: opts.size || rand(6, 12),
        rot: rand(0, Math.PI * 2), vr: rand(-0.2, 0.2),
        color: COLORS[(Math.random() * COLORS.length) | 0],
        shape: opts.hearts ? "heart" : r < 0.25 ? "heart" : r < 0.65 ? "rect" : "circle",
        life: 0, ttl: opts.ttl || rand(150, 230), seed: rand(0, 100),
      };
    }
    function burst({ x = W / 2, y = H / 3, count = 120, power = 1, hearts = false, spread = Math.PI * 2, angle = -Math.PI / 2, size } = {}) {
      if (reduceMotion) return;
      for (let i = 0; i < count; i++) {
        const a = angle + (Math.random() - 0.5) * spread;
        const v = rand(3, 10) * power;
        parts.push(make(x, y, Math.cos(a) * v, Math.sin(a) * v, { hearts, size }));
      }
      start();
    }
    function rain(count = 100) {
      if (reduceMotion) return;
      for (let i = 0; i < count; i++) {
        parts.push(make(rand(0, W), rand(-H * 0.6, -10), rand(-1, 1), rand(1.5, 3.5), { ttl: rand(320, 480) }));
      }
      start();
    }
    function start() { if (!raf) raf = requestAnimationFrame(tick); }
    function tick() {
      if (canvasStale(canvas)) resize();
      wipe(canvas, ctx);
      parts = parts.filter((p) => p.life < p.ttl && p.y < H + 40);
      for (const p of parts) {
        p.vx *= 0.985;
        p.vy = Math.min(p.vy * 0.985 + 0.12, 3.4);
        p.x += p.vx + Math.sin(p.life * 0.06 + p.seed) * 0.7;
        p.y += p.vy;
        p.rot += p.vr;
        p.life++;
        const fade = Math.max(0, (p.life - p.ttl * 0.75) / (p.ttl * 0.25));
        ctx.save();
        ctx.globalAlpha = 1 - fade;
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot);
        ctx.fillStyle = p.color;
        if (p.shape === "heart") { heartPath(ctx, p.size * 0.7); ctx.fill(); }
        else if (p.shape === "rect") { ctx.scale(1, Math.cos(p.life * 0.12 + p.seed)); ctx.fillRect(-p.size / 2, -p.size / 4, p.size, p.size / 2); }
        else { ctx.beginPath(); ctx.arc(0, 0, p.size / 3, 0, Math.PI * 2); ctx.fill(); }
        ctx.restore();
      }
      raf = parts.length ? requestAnimationFrame(tick) : (wipe(canvas, ctx), null);
    }
    return { burst, rain };
  })();

  /* =========================================================
     AMBIENT FLOATING HEARTS, PETALS & GLOWING PARTICLES
     ========================================================= */
  const Ambient = (() => {
    const canvas = $("#ambient");
    const ctx = canvas.getContext("2d");
    let W = 0, H = 0, parts = [], raf = null, running = false;
    const HEARTS = ["#f48fb1", "#e0486f", "#f6c1cc", "#c2185b"];
    const PETALS = ["#f8a5b8", "#e7768f", "#f6c1cc", "#d94f6f"];

    function resize() { ({ w: W, h: H } = fitCanvas(canvas, ctx)); }

    function spawn(p, initial) {
      const r = Math.random();
      p.type = r < 0.4 ? "heart" : r < 0.75 ? "petal" : "sparkle";
      p.x = rand(0, W);
      p.seed = rand(0, 100);
      p.rot = rand(0, Math.PI * 2);
      p.vr = rand(-0.015, 0.015);
      if (p.type === "heart") {
        p.size = rand(5, 12); p.vy = rand(-0.7, -0.3); p.alpha = rand(0.25, 0.55);
        p.color = HEARTS[(Math.random() * HEARTS.length) | 0];
        p.y = initial ? rand(0, H) : H + 20;
      } else if (p.type === "petal") {
        p.size = rand(6, 11); p.vy = rand(0.4, 0.9); p.alpha = rand(0.45, 0.8);
        p.color = PETALS[(Math.random() * PETALS.length) | 0];
        p.vr = rand(-0.03, 0.03);
        p.y = initial ? rand(0, H) : -20;
      } else {
        p.size = rand(1.2, 2.6); p.vy = rand(-0.25, -0.05); p.alpha = rand(0.4, 0.9);
        p.color = Math.random() < 0.5 ? "255,236,190" : "255,214,226";
        p.y = initial ? rand(0, H) : H + 10;
      }
      return p;
    }

    function init() {
      resize();
      const count = isSmall() ? 16 : 28;
      parts = Array.from({ length: count }, () => spawn({}, true));
    }

    function tick(t) {
      if (canvasStale(canvas)) resize();
      wipe(canvas, ctx);
      for (const p of parts) {
        p.y += p.vy;
        p.x += Math.sin(t * 0.0006 + p.seed) * (p.type === "petal" ? 0.8 : 0.35);
        p.rot += p.vr;
        if (p.y < -30 || p.y > H + 30) spawn(p, false);

        ctx.save();
        ctx.translate(p.x, p.y);
        if (p.type === "heart") {
          ctx.globalAlpha = p.alpha;
          ctx.rotate(Math.sin(t * 0.001 + p.seed) * 0.3);
          ctx.fillStyle = p.color;
          heartPath(ctx, p.size); ctx.fill();
        } else if (p.type === "petal") {
          ctx.globalAlpha = p.alpha;
          ctx.rotate(p.rot);
          ctx.scale(1, Math.cos(t * 0.002 + p.seed) * 0.5 + 0.6);
          ctx.fillStyle = p.color;
          const s = p.size;
          ctx.beginPath();
          ctx.moveTo(0, -s);
          ctx.quadraticCurveTo(s, -s * 0.2, 0, s);
          ctx.quadraticCurveTo(-s, -s * 0.2, 0, -s);
          ctx.fill();
        } else {
          const tw = 0.5 + 0.5 * Math.sin(t * 0.003 + p.seed);
          ctx.fillStyle = `rgba(${p.color},${p.alpha * tw * 0.25})`;
          ctx.beginPath(); ctx.arc(0, 0, p.size * 3.2, 0, Math.PI * 2); ctx.fill();
          ctx.fillStyle = `rgba(${p.color},${p.alpha * tw})`;
          ctx.beginPath(); ctx.arc(0, 0, p.size, 0, Math.PI * 2); ctx.fill();
        }
        ctx.restore();
      }
      raf = requestAnimationFrame(tick);
    }

    function start() {
      if (reduceMotion || running) return;
      running = true;
      if (!parts.length) init();
      raf = requestAnimationFrame(tick);
    }
    function stop() {
      running = false;
      cancelAnimationFrame(raf);
      raf = null;
      wipe(canvas, ctx);
    }
    window.addEventListener("resize", () => { if (parts.length) resize(); });
    document.addEventListener("visibilitychange", () => {
      if (document.hidden) { cancelAnimationFrame(raf); raf = null; }
      else if (running && !raf) raf = requestAnimationFrame(tick);
    });
    return { start, stop };
  })();

  /* =========================================================
     LOADER → WELCOME
     ========================================================= */
  const loader = $("#loader");
  const t0 = performance.now();
  let loaderDone = false;
  function hideLoader() {
    if (loaderDone) return;
    loaderDone = true;
    const delay = Math.max(0, 1500 - (performance.now() - t0));
    setTimeout(() => {
      loader.classList.add("is-done");
      document.body.classList.add("is-loaded");
      Ambient.start();
    }, reduceMotion ? 0 : delay);
  }
  if (document.readyState === "complete") hideLoader();
  else window.addEventListener("load", hideLoader);
  setTimeout(hideLoader, 4500); // never wait forever on slow networks

  /* =========================================================
     MUSIC
     ========================================================= */
  const audio = $("#bgMusic");
  audio.src = CONFIG.music;
  let fadeTimer;

  function playMusic() {
    if (!audio.paused) return Promise.resolve(true);
    audio.volume = 0;
    const p = audio.play();
    if (!p) return Promise.resolve(false);
    return p.then(() => {
      clearInterval(fadeTimer);
      fadeTimer = setInterval(() => {
        audio.volume = Math.min(0.6, audio.volume + 0.03);
        if (audio.volume >= 0.6) clearInterval(fadeTimer);
      }, 100);
      return true;
    }).catch(() => false);
  }
  /* Autoplay: try as soon as the page opens. Browsers usually block sound
     until the first interaction, so if blocked, start on her first tap,
     click, or key press anywhere on the page. */
  /* iPhone Safari only lets sound start from touchend / click / keydown,
     so listen for all of them and stop listening once the song is playing. */
  const UNLOCK_EVENTS = ["pointerdown", "touchstart", "touchend", "click", "keydown"];
  function unlockAudio() {
    playMusic().then((ok) => {
      if (ok) UNLOCK_EVENTS.forEach((t) => document.removeEventListener(t, unlockAudio, true));
    });
  }
  playMusic().then((ok) => {
    if (!ok) UNLOCK_EVENTS.forEach((t) => document.addEventListener(t, unlockAudio, { capture: true, passive: true }));
  });

  /* =========================================================
     OPEN THE SURPRISE
     ========================================================= */
  const welcome = $("#welcome");
  const main = $("#main");
  $("#openSurprise").addEventListener("click", () => {
    playMusic();
    window.scrollTo(0, 0);
    document.body.classList.add("is-open");
    welcome.classList.add("is-leaving");
    main.removeAttribute("aria-hidden");
    main.inert = false;
    main.removeAttribute("inert");
    Confetti.burst({ x: window.innerWidth / 2, y: window.innerHeight * 0.6, count: isSmall() ? 90 : 150, power: 1.2 });

    setTimeout(() => {
      welcome.hidden = true;
      document.body.classList.remove("is-locked");
      startObservers();
      onScroll();
    }, reduceMotion ? 50 : 1300);
  });

  /* =========================================================
     SCROLL: REVEALS, PROGRESS BAR, TIMELINE
     ========================================================= */
  const hooks = {
    birthday() { setTimeout(() => Confetti.rain(isSmall() ? 70 : 120), 700); },
    counter() { animateDays(); },
  };

  function startObservers() {
    const revealIO = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        e.target.classList.add("is-visible");
        const chapter = e.target.closest(".chapter");
        if (chapter) chapter.classList.add("is-active");
        revealIO.unobserve(e.target);
      }
    }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });
    $$(".reveal, .reveal-chars").forEach((el) => revealIO.observe(el));

    const hookIO = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        const fn = hooks[e.target.dataset.onReveal];
        if (fn) fn();
        hookIO.unobserve(e.target);
      }
    }, { threshold: 0.25 });
    $$("[data-on-reveal]").forEach((el) => hookIO.observe(el));
  }

  const progressBar = $("#progressBar");
  const timelineWrap = $("#timelineWrap");
  const timelineFill = $("#timelineFill");
  let scrollTicking = false;
  function onScroll() {
    if (scrollTicking) return;
    scrollTicking = true;
    requestAnimationFrame(() => {
      const max = document.documentElement.scrollHeight - window.innerHeight;
      progressBar.style.transform = `scaleX(${max > 0 ? Math.min(1, window.scrollY / max) : 0})`;
      const r = timelineWrap.getBoundingClientRect();
      const fill = Math.min(1, Math.max(0, (window.innerHeight * 0.6 - r.top) / r.height));
      timelineFill.style.setProperty("--fill", fill.toFixed(4));
      scrollTicking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);

  /* =========================================================
     DAYS-TOGETHER COUNTER
     ========================================================= */
  const units = {
    days: $('[data-unit="days"]'), hours: $('[data-unit="hours"]'),
    minutes: $('[data-unit="minutes"]'), seconds: $('[data-unit="seconds"]'),
  };
  const totalHoursEl = $("#totalHours");
  let daysAnimating = false;
  const pad = (n) => String(n).padStart(2, "0");

  function diffNow() {
    const ms = Math.max(0, Date.now() - startDate.getTime());
    return {
      days: Math.floor(ms / 864e5),
      hours: Math.floor(ms / 36e5) % 24,
      minutes: Math.floor(ms / 6e4) % 60,
      seconds: Math.floor(ms / 1e3) % 60,
      totalHours: Math.floor(ms / 36e5),
    };
  }
  function updateCounter() {
    const d = diffNow();
    if (!daysAnimating) units.days.textContent = d.days.toLocaleString("en-US");
    units.hours.textContent = pad(d.hours);
    units.minutes.textContent = pad(d.minutes);
    units.seconds.textContent = pad(d.seconds);
    totalHoursEl.textContent = d.totalHours.toLocaleString("en-US");
  }
  function animateDays() {
    if (reduceMotion) return;
    const target = diffNow().days;
    const dur = 2200, from = performance.now();
    daysAnimating = true;
    (function step(now) {
      const k = Math.min(1, (now - from) / dur);
      const eased = 1 - Math.pow(1 - k, 4);
      units.days.textContent = Math.round(target * eased).toLocaleString("en-US");
      if (k < 1) requestAnimationFrame(step);
      else daysAnimating = false;
    })(from);
  }
  updateCounter();
  setInterval(updateCounter, 1000);

  /* =========================================================
     BIRTHDAY CAKE
     ========================================================= */
  const cake = $("#cake");
  const blowBtn = $("#blowBtn");
  const cakeWish = $("#cakeWish");
  function toggleCandles() {
    const blown = !cake.classList.contains("is-blown");
    cake.classList.toggle("is-blown", blown);
    if (blown) {
      cakeWish.textContent = "Your wish is already on its way ✨";
      blowBtn.textContent = "Light the candles again 🕯️";
      const r = cake.getBoundingClientRect();
      setTimeout(() => Confetti.burst({ x: r.left + r.width / 2, y: r.top + r.height * 0.25, count: isSmall() ? 70 : 110, power: 0.9 }), 350);
    } else {
      cakeWish.textContent = "Close your eyes and make a wish…";
      blowBtn.textContent = "Make a wish & blow 🕯️";
    }
  }
  blowBtn.addEventListener("click", toggleCandles);
  cake.addEventListener("click", toggleCandles);

  /* =========================================================
     REASON CARDS
     ========================================================= */
  $("#reasonsGrid").addEventListener("click", (e) => {
    const card = e.target.closest(".reason-card");
    if (!card) return;
    const flipped = card.classList.toggle("is-flipped");
    card.setAttribute("aria-pressed", String(flipped));
    if (flipped) {
      Confetti.burst({ x: e.clientX || window.innerWidth / 2, y: e.clientY || window.innerHeight / 2, count: 14, power: 0.45, hearts: true, size: 10 });
    }
  });

  /* =========================================================
     LETTER / ENVELOPE
     ========================================================= */
  const envelope = $("#envelope");
  const letterStage = $("#letterStage");
  const envelopeWrap = $(".envelope-wrap");
  const paper = $("#letterPaper");
  envelope.addEventListener("click", () => {
    if (envelope.classList.contains("is-open")) return;
    envelope.classList.add("is-open");
    envelope.setAttribute("aria-expanded", "true");
    setTimeout(() => envelopeWrap.classList.add("is-leaving"), reduceMotion ? 0 : 1500);
    setTimeout(() => {
      letterStage.classList.add("is-reading");
      paper.focus({ preventScroll: true });
      const top = paper.getBoundingClientRect().top + window.scrollY - 90;
      if (paper.getBoundingClientRect().top < 0 || paper.getBoundingClientRect().top > window.innerHeight * 0.5) {
        window.scrollTo({ top, behavior: reduceMotion ? "auto" : "smooth" });
      }
    }, reduceMotion ? 0 : 2100);
  });
  $("#foldLetter").addEventListener("click", () => {
    letterStage.classList.remove("is-reading");
    envelopeWrap.classList.remove("is-leaving");
    envelope.classList.remove("is-open");
    envelope.setAttribute("aria-expanded", "false");
    envelope.focus({ preventScroll: true });
    $("#letter").scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth" });
  });

  /* =========================================================
     LOVE JAR
     ========================================================= */
  const jar = $("#loveJar");
  const jarHearts = $("#jarHearts");
  const jarNote = $("#jarNote");
  const jarText = $("#jarNoteText");
  const jarCount = $("#jarNoteCount");
  const JAR_COLORS = ["#e0486f", "#f48fb1", "#ff9ab4", "#cdbdf0", "#f3e1b5", "#b3193b"];
  const notes = CONFIG.loveNotes;
  let jarOrder = [], jarPos = 0;

  function fillJar() {
    jarOrder = notes.map((_, i) => i).sort(() => Math.random() - 0.5);
    jarPos = 0;
    jarHearts.innerHTML = notes.map((_, i) => {
      const col = i % 4, row = Math.floor(i / 4);
      const x = 12 + col * 21 + (Math.random() * 8 - 4);
      const y = 78 - row * 17 + (Math.random() * 6 - 3);
      return `<svg class="jar__heart" style="left:${x}%; top:${y}%; --r:${Math.round(Math.random() * 50 - 25)}deg; fill:${JAR_COLORS[i % JAR_COLORS.length]}"><use href="#i-heart"/></svg>`;
    }).join("");
  }
  fillJar();

  jar.addEventListener("click", () => {
    if (jarPos >= jarOrder.length) {
      fillJar();
      toast("I filled the jar up again, because I'll never run out of things to tell you ❤️");
    }
    const hearts = $$(".jar__heart:not(.is-taken)", jarHearts);
    if (hearts.length) hearts[hearts.length - 1].classList.add("is-taken");

    jarText.textContent = notes[jarOrder[jarPos]];
    jarPos++;
    jarCount.textContent = `Note ${jarPos} of ${notes.length}`;

    jarNote.classList.remove("is-shown");
    void jarNote.offsetWidth; // restart the unfold animation
    jarNote.classList.add("is-shown");
    jar.classList.remove("is-shaking");
    void jar.offsetWidth;
    jar.classList.add("is-shaking");

    const r = jar.getBoundingClientRect();
    Confetti.burst({ x: r.left + r.width / 2, y: r.top + r.height * 0.2, count: 14, power: 0.5, hearts: true, size: 10 });
  });

  /* =========================================================
     FINAL SURPRISE — NIGHT SKY, FIREWORKS & MESSAGES
     ========================================================= */
  const Finale = (() => {
    const overlay = $("#finaleOverlay");
    const canvas = $("#finaleSky");
    const ctx = canvas.getContext("2d");
    const stage = $("#finaleStage");
    const lines = $$(".finale__line", stage);
    const final = $("#finaleFinal");
    const trigger = $("#finaleBtn");
    const FW_COLORS = ["#ff8fab", "#ffd6e0", "#f3e1b5", "#cdbdf0", "#ff5a7e", "#fff3d6", "#b39ddb"];

    let W = 0, H = 0, stars = [], rockets = [], sparks = [], hearts = [];
    let raf = null, isOpen = false, run = 0, level = 0, lastLaunch = 0, nextShoot = 0, shooting = null;

    function resize() {
      ({ w: W, h: H } = fitCanvas(canvas, ctx));
      const count = Math.min(240, Math.round((W * H) / 5500));
      stars = Array.from({ length: count }, () => ({
        x: rand(0, W), y: rand(0, H * 0.92), r: rand(0.3, 1.6),
        a: rand(0.3, 1), sp: rand(0.0008, 0.003), ph: rand(0, 6.28),
      }));
      hearts = Array.from({ length: isSmall() ? 7 : 12 }, () => newHeart(true));
    }
    function newHeart(initial) {
      return { x: rand(0, W), y: initial ? rand(0, H) : H + 30, s: rand(6, 14), vy: rand(0.25, 0.6), a: rand(0.25, 0.6), seed: rand(0, 100) };
    }

    function launch() {
      rockets.push({
        x: rand(W * 0.15, W * 0.85), y: H + 10,
        vx: rand(-0.6, 0.6), vy: -rand(H * 0.009 + 5, H * 0.011 + 7),
        targetY: rand(H * 0.12, H * 0.45),
        color: FW_COLORS[(Math.random() * FW_COLORS.length) | 0],
      });
    }
    function explode(x, y, color) {
      const heartShape = Math.random() < 0.4;
      const n = isSmall() ? 46 : 74;
      const speed = rand(2.6, 4);
      for (let i = 0; i < n; i++) {
        let vx, vy;
        if (heartShape) {
          const t = (i / n) * Math.PI * 2;
          vx = 16 * Math.pow(Math.sin(t), 3) / 16 * speed;
          vy = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t)) / 16 * speed;
        } else {
          const a = rand(0, Math.PI * 2), v = rand(0.4, 1) * speed * 1.2;
          vx = Math.cos(a) * v; vy = Math.sin(a) * v;
        }
        sparks.push({ x, y, px: x, py: y, vx, vy, life: 0, ttl: rand(60, 95), color: Math.random() < 0.25 ? "#fff6e6" : color, size: rand(1.2, 2.4) });
      }
    }
    function grandFinale() {
      for (let k = 0; k < 6; k++) {
        setTimeout(() => {
          if (isOpen) explode(rand(W * 0.15, W * 0.85), rand(H * 0.12, H * 0.45), FW_COLORS[k % FW_COLORS.length]);
        }, k * 320);
      }
    }

    function draw(t) {
      if (canvasStale(canvas)) resize();
      wipe(canvas, ctx);

      // twinkling stars
      for (const s of stars) {
        const a = s.a * (0.55 + 0.45 * Math.sin(t * s.sp + s.ph));
        ctx.fillStyle = `rgba(255,248,235,${a})`;
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.fill();
      }

      // shooting star
      if (!shooting && t > nextShoot) {
        shooting = { x: rand(W * 0.2, W), y: rand(0, H * 0.3), vx: -rand(9, 13), vy: rand(3, 5), life: 0 };
        nextShoot = t + rand(4000, 9000);
      }
      if (shooting) {
        const s = shooting;
        const g = ctx.createLinearGradient(s.x, s.y, s.x - s.vx * 10, s.y - s.vy * 10);
        g.addColorStop(0, "rgba(255,255,255,.9)");
        g.addColorStop(1, "rgba(255,255,255,0)");
        ctx.strokeStyle = g; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.moveTo(s.x, s.y); ctx.lineTo(s.x - s.vx * 10, s.y - s.vy * 10); ctx.stroke();
        s.x += s.vx; s.y += s.vy; s.life++;
        if (s.life > 60 || s.x < -100 || s.y > H) shooting = null;
      }

      // floating hearts
      for (const h of hearts) {
        h.y -= h.vy;
        h.x += Math.sin(t * 0.0008 + h.seed) * 0.4;
        if (h.y < -30) Object.assign(h, newHeart(false));
        ctx.save();
        ctx.translate(h.x, h.y);
        ctx.globalAlpha = h.a;
        ctx.fillStyle = "#ff8fab";
        heartPath(ctx, h.s); ctx.fill();
        ctx.restore();
      }

      // fireworks
      if (level > 0 && t - lastLaunch > (level === 1 ? 1500 : 850) + rand(0, 500)) {
        launch();
        lastLaunch = t;
      }
      ctx.globalCompositeOperation = "lighter";
      for (let i = rockets.length - 1; i >= 0; i--) {
        const r = rockets[i];
        r.x += r.vx; r.y += r.vy; r.vy += 0.06;
        ctx.fillStyle = "rgba(255,240,220,.9)";
        ctx.beginPath(); ctx.arc(r.x, r.y, 2, 0, Math.PI * 2); ctx.fill();
        if (r.y <= r.targetY || r.vy >= -0.5) { explode(r.x, r.y, r.color); rockets.splice(i, 1); }
      }
      ctx.lineCap = "round";
      for (let i = sparks.length - 1; i >= 0; i--) {
        const p = sparks[i];
        p.px = p.x; p.py = p.y;
        p.vx *= 0.975; p.vy = p.vy * 0.975 + 0.035;
        p.x += p.vx; p.y += p.vy; p.life++;
        const a = 1 - p.life / p.ttl;
        if (a <= 0) { sparks.splice(i, 1); continue; }
        ctx.globalAlpha = a;
        ctx.strokeStyle = p.color;
        ctx.lineWidth = p.size;
        ctx.beginPath(); ctx.moveTo(p.px - p.vx * 2, p.py - p.vy * 2); ctx.lineTo(p.x, p.y); ctx.stroke();
      }
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = "source-over";

      raf = requestAnimationFrame(draw);
    }

    function drawStatic() { // reduced motion: a calm, still starry sky
      ctx.clearRect(0, 0, W, H);
      for (const s of stars) {
        ctx.fillStyle = `rgba(255,248,235,${s.a})`;
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2); ctx.fill();
      }
    }

    function reset() {
      lines.forEach((l) => l.classList.remove("is-shown", "is-gone"));
      stage.classList.remove("is-done");
      final.classList.remove("is-shown");
      rockets = []; sparks = []; level = 0;
      overlay.scrollTop = 0;
    }

    async function sequence() {
      const myRun = ++run;
      const alive = () => isOpen && myRun === run;
      reset();

      if (reduceMotion) {
        stage.classList.add("is-done");
        final.classList.add("is-shown");
        return;
      }

      await wait(1800);
      for (let i = 0; i < lines.length; i++) {
        if (!alive()) return;
        const last = i === lines.length - 1;
        lines[i].classList.add("is-shown");
        if (last) { level = 1; launch(); }
        await wait(last ? 4400 : 3800);
        if (!alive()) return;
        lines[i].classList.remove("is-shown");
        lines[i].classList.add("is-gone");
        await wait(1300);
      }
      if (!alive()) return;
      stage.classList.add("is-done");
      final.classList.add("is-shown");
      level = 2;
      setTimeout(() => { if (alive()) grandFinale(); }, 1400);
    }

    function open() {
      isOpen = true;
      overlay.hidden = false;
      document.body.classList.add("finale-open");
      Ambient.stop();
      resize();
      if (!audio.error) playMusic();
      requestAnimationFrame(() => overlay.classList.add("is-open"));
      if (reduceMotion) drawStatic();
      else { cancelAnimationFrame(raf); raf = requestAnimationFrame(draw); }
      $("#finaleClose").focus({ preventScroll: true });
      sequence();
    }
    function close() {
      isOpen = false;
      run++;
      overlay.classList.remove("is-open");
      document.body.classList.remove("finale-open");
      setTimeout(() => {
        if (isOpen) return;
        overlay.hidden = true;
        cancelAnimationFrame(raf); raf = null;
        reset();
      }, 900);
      Ambient.start();
      trigger.focus({ preventScroll: true });
    }

    trigger.addEventListener("click", open);
    $("#finaleClose").addEventListener("click", close);
    $("#finaleReplay").addEventListener("click", sequence);
    window.addEventListener("resize", () => { if (isOpen) { resize(); if (reduceMotion) drawStatic(); } });
    document.addEventListener("visibilitychange", () => {
      if (!isOpen || reduceMotion) return;
      if (document.hidden) { cancelAnimationFrame(raf); raf = null; }
      else if (!raf) raf = requestAnimationFrame(draw);
    });

    return { close, get isOpen() { return isOpen; } };
  })();

  /* =========================================================
     KEYBOARD
     ========================================================= */
  document.addEventListener("keydown", (e) => {
    if (Finale.isOpen && e.key === "Escape") Finale.close();
  });

  /* =========================================================
     LITTLE HEARTS WHEREVER SHE TAPS
     ========================================================= */
  main.addEventListener("click", (e) => {
    if (e.detail === 0 || e.target.closest("button, a, .cake, .envelope")) return;
    Confetti.burst({ x: e.clientX, y: e.clientY, count: 7, power: 0.35, hearts: true, size: 9 });
  });
})();
