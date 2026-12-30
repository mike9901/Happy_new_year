import html


NAME = "Любовь морковь"
TITLE = f"С Новым 2027 годом, {NAME}"
SUBTITLE = "Небольшой скромненький подарок для тебя"
CIRCLE_VIDEO_FILE = "circle.mp4"
CIRCLE_VIDEO_CAPTION = "А это твой первый кружок"
LOVE_PHOTO_FILE = "122.jpg"
LOVE_TITLE = "I love you ❤️"

# Если хочешь проверить салют и разблокировку кнопки прямо сейчас — поставь True
# Перед тем как кидать ссылку девушке, обязательно верни False!
TEST_UNLOCK_SCARY = False

START_DATE = "2026-10-01T00:00:00"

# Сообщения для кнопки «Я скучаю»
MISS_MESSAGES = [
    "Сильно сильно тебя обнимаю",
    "Цьомаю тебя 😘",
    "Я тоже по тебе безумно скучаю Буся ❤️",
    "Скоро обязательно увидимся, обещаю ",
    "Знай что ты у меня самая лучшая ✨",
]

# Твоё главное поздравление
LETTER_PARAGRAPHS = [
    "Моя дорогая любовь,",
    "Наверное, это будет самая важная часть моего небольшого электронного презента. Для начала я хочу поздравить тебя с наступающим Новым годом! В новом году я желаю тебе всего наилучшего, дальнейших успехов в учёбе, ну и в карьере каштанного бизнеса, конечно.",
    "Но самое главное, что я хотел бы сделать — это поблагодарить тебя за эти невероятные 3 месяца общения с тобой. Для меня это были лучшие моменты, и моя жизнь правда стала лучше благодаря тебе и твоей доброте. Ещё раз огромное спасибо тебе за этот год.",
    "Предлагаю тебе вместе встретить этот 2027 год! Хотя мы сейчас и не рядом, я надеюсь, что в следующем году наши отношения будут такими же крепкими и сильными, а главное — долгими и счастливыми. Хочу, чтобы мы вошли в этот новый год в любви и всегда были рядом, даже на расстоянии.",
    "Люблю тебя, моё самое дорогое солнышко!",
]
SIGNATURE = "С любовью, твой ❤️Мики"

# Ваши фото из папки Photos/
Photos = [
    ("1.jpg", "Самая"),
    ("2.jpg", "красивая"),
    ("3.jpg", "девочка"),
    ("4.jpg", "мили"),
    ("10.jpg", "МОНИКА"),
    ("6.jpg", "мы"),
    ("9.jpg", "еще мы"),
    ("8.jpg", "снова мы"),
    ("7.jpg", "ну конечно же мы"),
    ("5.jpg", "ты и я и моня"),
    ("b2.jpg", "Ну конечно я люблю твой бицепс"),
    ("45.png", "очень"),
    ("11.jpg", "писюля мая"),
    ("13.jpg", "это просто афигенно"),
    ("12.jpg", "ну какая ты милашкаа люблю тебя"),
]

# Видео-эдит из папки videos/
VIDEO_FILE = "edit.mp4"
VIDEO_TITLE = "Супер эдит только для тебя"
VIDEO_CAPTION = "Включай"

# Страшная фотка из папки Photos/
SCARY_FILE = "scary.jpg"
SCARY_TITLE = "Бу👻"
SCARY_CAPTION = "я знаю тебе страшно"

# Комплименты / причины
COMPLIMENTS = [
    "Моя девушка самая красивая на свете",
    "Она невероятно вкусно готовит (жду печеньки).",
    "Просто за то, что она есть в моей жизни.",
    "Потому что она мой любимый пучеглазик",
    "Также она невероятно милая",
    "Она очень добрая и заботливая",
    "С ней невероятно интересно и комфортно общаться",
]

# Новогодние купоны-желания
COUPONS = [
    ("☕ Katzenkafe", "Любой кофейок и десерт на твой выбор."),
    ("🎬 Вечер кино", "Мы выбираем фильм и потом лежим в обнимку."),
    ("🤗 Обнимашки, целовашки", "Действует круглосуточно(короче всегда можно)."),
    ("✨ Ну и конечно массаж", "Да именно пяток, знаю хочешь."),
]

# ==========================================================
# ДАЛЬШЕ КОД ГЕНЕРАТОРА (МОЖНО НЕ ТРОГАТЬ)
# ==========================================================

letter_html = "\n".join(
    f"      <p>{html.escape(p)}</p>" for p in LETTER_PARAGRAPHS
)

Photos_html = "\n".join(
    f"""      <figure class="photo-card">
        <img src="Photos/{html.escape(filename)}" alt="{html.escape(caption)}" loading="lazy">
        <figcaption>{html.escape(caption)}</figcaption>
      </figure>"""
    for filename, caption in Photos
)

coupons_html = "\n".join(
    f"""      <button class="coupon" type="button" onclick="this.classList.toggle('open')">
        <span class="coupon-front">🎁 Подарок №{i}</span>
        <span class="coupon-back"><strong>{html.escape(title)}</strong><small>{html.escape(desc)}</small></span>
      </button>"""
    for i, (title, desc) in enumerate(COUPONS, start=1)
)

compliments_js = ",\n      ".join(
    f'"{html.escape(c)}"' for c in COMPLIMENTS
)

test_unlock_js = "true" if TEST_UNLOCK_SCARY else "false"

miss_messages_js = ",\n      ".join(
    f'"{html.escape(m)}"' for m in MISS_MESSAGES
)

FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '  <link href="https://fonts.googleapis.com/css2?family=Marck+Script&family=Montserrat:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,500&display=swap" rel="stylesheet">'
)

# ---------- 1. ГЛАВНАЯ СТРАНИЦА (index.html) ----------
index_html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(TITLE)}</title>
  {FONTS_LINK}
  <style>
    :root {{
      --bg1: #0b132b;
      --bg2: #1c2541;
      --card: rgba(255, 255, 255, 0.08);
      --border: rgba(255, 255, 255, 0.16);
      --text: #f8f5f0;
      --muted: #cbd5e1;
      --gold: #f4c95d;
      --gold-light: #fff3b0;
      --rose: #ff6b8b;
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      min-height: 100vh;
      font-family: "Montserrat", sans-serif;
      color: var(--text);
      background: radial-gradient(circle at top, #1f325c 0%, var(--bg1) 55%, #070b18 100%);
      overflow-x: hidden;
      padding: 24px 16px 60px;
    }}

    canvas#snow, canvas#fireworks {{
      position: fixed;
      inset: 0;
      pointer-events: none;
    }}
    canvas#snow {{ z-index: 0; }}
    canvas#fireworks {{ z-index: 5; }}

    .container {{
      position: relative;
      z-index: 1;
      max-width: 820px;
      margin: 0 auto;
      display: flex;
      flex-direction: column;
      gap: 24px;
    }}

    header {{
      text-align: center;
      padding: 40px 20px 18px;
    }}

    .badge {{
      display: inline-block;
      padding: 6px 16px;
      border-radius: 999px;
      background: rgba(244, 201, 93, 0.14);
      border: 1px solid rgba(244, 201, 93, 0.45);
      color: var(--gold);
      font-size: 13px;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: 16px;
    }}

    h1 {{
      margin: 0 0 12px;
      font-family: "Marck Script", cursive;
      font-size: clamp(2.6rem, 6.5vw, 4.1rem);
      font-weight: 400;
      line-height: 1.15;
      background: linear-gradient(90deg, #fff3b0, #f4c95d, #ffb3c6, #fff3b0);
      background-size: 250% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      animation: shimmer 5s linear infinite, floatIn 1.2s ease-out;
      filter: drop-shadow(0 0 18px rgba(244, 201, 93, 0.35));
    }}

    @keyframes shimmer {{
      to {{ background-position: 250% center; }}
    }}

    @keyframes floatIn {{
      from {{ opacity: 0; transform: translateY(18px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    header p {{
      margin: 0;
      color: var(--muted);
      font-size: 1.02rem;
    }}

    .card {{
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 22px;
      padding: 26px 24px;
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      box-shadow: 0 16px 40px rgba(0, 0, 0, 0.25);
    }}

    h2 {{
      margin: 0 0 14px;
      font-family: "Playfair Display", serif;
      font-size: 1.55rem;
      color: var(--gold);
      font-weight: 600;
    }}

    .countdown {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      text-align: center;
    }}

    .time-box {{
      background: rgba(255, 255, 255, 0.06);
      border-radius: 14px;
      padding: 14px 8px;
      border: 1px solid rgba(244, 201, 93, 0.15);
    }}

    .time-num {{
      display: block;
      font-size: 1.75rem;
      font-weight: 700;
      color: var(--text);
    }}

    .time-label {{
      font-size: 0.78rem;
      color: var(--muted);
    }}

    #ny-message {{
      display: none;
      text-align: center;
      font-family: "Playfair Display", serif;
      font-size: 1.5rem;
      color: var(--gold-light);
      margin: 8px 0 0;
      text-shadow: 0 0 16px rgba(244, 201, 93, 0.55);
      animation: floatIn 0.8s ease-out;
    }}

    /* Кнопки перехода на другие страницы */
    .nav-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
    }}

    .nav-btn {{
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      text-decoration: none;
      padding: 18px 20px;
      border-radius: 18px;
      font-weight: 600;
      font-size: 1.02rem;
      text-align: center;
      transition: transform 0.2s ease, box-shadow 0.2s ease, filter 0.2s ease;
    }}

    .nav-btn.video-btn {{
      background: linear-gradient(135deg, #f4c95d, #d99b26);
      color: #14192d;
      box-shadow: 0 10px 26px rgba(244, 201, 93, 0.28);
    }}

    .nav-btn.video-btn:hover {{
      transform: translateY(-3px);
      box-shadow: 0 14px 32px rgba(244, 201, 93, 0.42);
    }}

    .nav-btn.secret-btn {{
      background: linear-gradient(135deg, #ff5d8f, #b5179e);
      color: #fff;
      box-shadow: 0 10px 26px rgba(255, 93, 143, 0.28);
    }}

    .nav-btn.secret-btn:hover:not(.locked) {{
      transform: translateY(-3px);
      box-shadow: 0 14px 32px rgba(255, 93, 143, 0.45);
    }}

    .nav-btn.locked {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px dashed rgba(255, 255, 255, 0.3);
      color: var(--muted);
      cursor: not-allowed;
      box-shadow: none;
      pointer-events: none;
    }}

    .secret-hint {{
      margin: 10px 0 0;
      font-size: 0.85rem;
      color: var(--muted);
      text-align: center;
    }}

    .letter p {{
      line-height: 1.75;
      color: #f1f5f9;
      margin: 0 0 12px;
      font-size: 0.98rem;
    }}

    .signature {{
      margin-top: 16px;
      text-align: right;
      font-family: "Playfair Display", serif;
      font-style: italic;
      color: var(--gold);
      font-size: 1.15rem;
    }}

    .gallery {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 14px;
    }}

    .photo-card {{
      margin: 0;
      background: rgba(255, 255, 255, 0.06);
      border-radius: 16px;
      overflow: hidden;
      border: 1px solid rgba(255, 255, 255, 0.12);
    }}

    .photo-card img {{
      width: 100%;
      height: 240px;
      object-fit: cover;
      display: block;
      background: #172038;
    }}

    .photo-card figcaption {{
      padding: 10px 12px;
      text-align: center;
      font-size: 0.9rem;
      color: var(--muted);
    }}

    .circle-box {{
      text-align: center;
    }}

    .circle-video {{
      width: 100%;
      max-width: 300px;
      aspect-ratio: 1 / 1;
      object-fit: cover;
      border-radius: 50%;
      border: 3px solid rgba(244, 201, 93, 0.65);
      box-shadow: 0 0 28px rgba(244, 201, 93, 0.25);
      background: #000;
    }}

    .compliment-box {{ text-align: center; }}

    #compliment-text {{
      min-height: 54px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.05rem;
      line-height: 1.5;
      margin-bottom: 16px;
      color: #fff;
    }}

    .btn {{
      appearance: none;
      border: none;
      cursor: pointer;
      padding: 12px 26px;
      border-radius: 999px;
      background: linear-gradient(135deg, var(--rose), #ff8fa3);
      color: #fff;
      font-family: "Montserrat", sans-serif;
      font-size: 0.98rem;
      font-weight: 600;
      transition: transform 0.15s ease;
      box-shadow: 0 8px 22px rgba(255, 107, 139, 0.35);
    }}

    .btn:hover {{ transform: translateY(-2px); }}

    .coupons {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 12px;
    }}

    .coupon {{
      appearance: none;
      cursor: pointer;
      min-height: 115px;
      border-radius: 16px;
      padding: 16px 14px;
      border: 1px dashed rgba(244, 201, 93, 0.55);
      background: rgba(244, 201, 93, 0.1);
      color: var(--text);
      font-family: "Montserrat", sans-serif;
      text-align: center;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.15s ease, background 0.2s ease;
    }}

    .coupon:hover {{ transform: translateY(-2px); }}
    .coupon .coupon-back {{ display: none; flex-direction: column; gap: 6px; }}
    .coupon.open {{ background: rgba(255, 107, 139, 0.16); border-style: solid; border-color: var(--rose); }}
    .coupon.open .coupon-front {{ display: none; }}
    .coupon.open .coupon-back {{ display: flex; }}
    .coupon strong {{ color: var(--gold); font-size: 0.98rem; }}
    .coupon small {{ color: #f1f5f9; font-size: 0.82rem; line-height: 1.35; }}
    

    footer {{
      text-align: center;
      color: var(--muted);
      font-size: 0.88rem;
      margin-top: 8px;
    }}

    @media (max-width: 520px) {{
      .countdown {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    .together-box {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      text-align: center;
    }}

    #miss-text {{
      min-height: 28px;
      margin: 14px 0 0;
      color: var(--gold-light);
      font-size: 1rem;
      font-weight: 500;
    }}

    .heart-burst {{
      position: fixed;
      font-size: 1.6rem;
      pointer-events: none;
      z-index: 999;
      animation: flyUp 1.8s ease-out forwards;
    }}

    @keyframes flyUp {{
      0% {{ opacity: 1; transform: translate(0, 0) scale(0.7); }}
      100% {{ opacity: 0; transform: translate(var(--dx), -180px) scale(1.3); }}
    }}

    @media (max-width: 520px) {{
      .together-box {{ grid-template-columns: repeat(2, 1fr); }}
    }}
  </style>
</head>
<body>
  <canvas id="snow"></canvas>
  <canvas id="fireworks"></canvas>

  <main class="container">
    <header>
      <div class="badge">✨ 2027 ✨</div>
      <h1>{html.escape(TITLE)}</h1>
      <p>{html.escape(SUBTITLE)}</p>
    </header>

    <section class="card">
      <h2>До Нового года осталось</h2>
      <div class="countdown" id="countdown">
        <div class="time-box"><span class="time-num" id="days">00</span><span class="time-label">дней</span></div>
        <div class="time-box"><span class="time-num" id="hours">00</span><span class="time-label">часов</span></div>
        <div class="time-box"><span class="time-num" id="minutes">00</span><span class="time-label">минут</span></div>
        <div class="time-box"><span class="time-num" id="seconds">00</span><span class="time-label">секунд</span></div>
      </div>
      <section class="card">
      <h2>Кстати мы общаемся уже</h2>
      <div class="together-box">
        <div class="time-box"><span class="time-num" id="t-days">00</span><span class="time-label">дней</span></div>
        <div class="time-box"><span class="time-num" id="t-hours">00</span><span class="time-label">часов</span></div>
        <div class="time-box"><span class="time-num" id="t-minutes">00</span><span class="time-label">минут</span></div>
        <div class="time-box"><span class="time-num" id="t-seconds">00</span><span class="time-label">секунд</span></div>
      </div>
    </section>

    <section class="card compliment-box">
      <h2>Если ты пися соскучилась нажми</h2>
      <button class="btn" type="button" onclick="sendHug()">скоро буду Люба не грусти</button>
      <p id="miss-text"></p>
    </section>
      <div id="ny-message">С Новым 2027 годом, Писяяя 🎆 Секретная кнопка кароче открыта</div>
    </section>

    <section class="card">
      <h2>Сюрпризы для тебя</h2>
      <div class="nav-grid">
        <a class="nav-btn video-btn" href="edit.html">🎬 потужный едит</a>
        <a class="nav-btn secret-btn locked" id="secret-btn" href="scary.html">🔒 Секретный сюрприз</a>
      </div>
      <p class="secret-hint" id="secret-hint">Эта кнопка откроется ровно в полночь 1 января ✨</p>
    </section>

    <section class="card letter">
      <h2>Маленькое письмо для тебя любимая</h2>
{letter_html}
      <div class="signature">{html.escape(SIGNATURE)}</div>
    </section>

    <section class="card">
      <h2>Наши моменты вместе и моя красотка</h2>
      <div class="gallery">
{Photos_html}
      </div>
    </section>

    <section class="card circle-box">
      <h2>{html.escape(CIRCLE_VIDEO_CAPTION)}</h2>
      <video class="circle-video" src="videos/{html.escape(CIRCLE_VIDEO_FILE)}" controls playsinline></video>
    </section>

    <section class="card compliment-box">
      <h2>Почему моя девушка самая лучшая</h2>
      <div id="compliment-text">Нажми ниже</div>
      <button class="btn" type="button" onclick="nextCompliment()">Показать причину ❤️</button>
    </section>

    <section class="card">
      <h2>Новогодние купоны для тебяя (нажми, чтобы открыть)</h2>
      <div class="coupons">
{coupons_html}
      </div>
    </section>
    <section class="card compliment-box">
      <a class="nav-btn secret-btn" href="love.html">💌 Нажми в самом конце</a>
    </section>

    <footer>Сделано с любовью специально для моей Буси • 2027</footer>
  </main>

  <script>
    const testUnlock = {test_unlock_js};
    const targetDate = new Date("2027-01-01T00:00:00").getTime();
    let unlocked = false;

    function unlockNewYear() {{
      if (unlocked) return;
      unlocked = true;
      document.getElementById("countdown").style.display = "none";
      document.getElementById("ny-message").style.display = "block";
      const secretBtn = document.getElementById("secret-btn");
      secretBtn.classList.remove("locked");
      secretBtn.textContent = "🎁 Не открывай";
      document.getElementById("secret-hint").textContent = "Я не советовал бы";
      startFireworks();
    }}

    function updateCountdown() {{
      if (testUnlock) {{
        unlockNewYear();
        return;
      }}
      const diff = targetDate - Date.now();
      if (diff <= 0) {{
        unlockNewYear();
        return;
      }}
      const days = Math.floor(diff / (1000 * 60 * 60 * 24));
      const hours = Math.floor((diff / (1000 * 60 * 60)) % 24);
      const minutes = Math.floor((diff / (1000 * 60)) % 60);
      const seconds = Math.floor((diff / 1000) % 60);
      document.getElementById("days").textContent = String(days).padStart(2, "0");
      document.getElementById("hours").textContent = String(hours).padStart(2, "0");
      document.getElementById("minutes").textContent = String(minutes).padStart(2, "0");
      document.getElementById("seconds").textContent = String(seconds).padStart(2, "0");
    }}
    updateCountdown();
    setInterval(updateCountdown, 1000);

    // Генератор комплиментов
    const compliments = [
      {compliments_js}
    ];
    let lastIndex = -1;
    function nextCompliment() {{
      let idx = Math.floor(Math.random() * compliments.length);
      if (compliments.length > 1 && idx === lastIndex) idx = (idx + 1) % compliments.length;
      lastIndex = idx;
      document.getElementById("compliment-text").textContent = compliments[idx];
    }}

    // Падающий снег
    const snowCanvas = document.getElementById("snow");
    const sCtx = snowCanvas.getContext("2d");
    let sw, sh, flakes = [];

    function resizeSnow() {{
      sw = snowCanvas.width = window.innerWidth;
      sh = snowCanvas.height = window.innerHeight;
    }}
    resizeSnow();
    window.addEventListener("resize", resizeSnow);

    for (let i = 0; i < 90; i++) {{
      flakes.push({{
        x: Math.random() * sw,
        y: Math.random() * sh,
        r: Math.random() * 2.4 + 1,
        speed: Math.random() * 1.1 + 0.4,
        drift: Math.random() * 0.6 - 0.3
      }});
    }}

    function drawSnow() {{
      sCtx.clearRect(0, 0, sw, sh);
      sCtx.fillStyle = "rgba(255, 255, 255, 0.82)";
      sCtx.beginPath();
      for (const f of flakes) {{
        sCtx.moveTo(f.x, f.y);
        sCtx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
        f.y += f.speed;
        f.x += f.drift;
        if (f.y > sh) {{ f.y = -5; f.x = Math.random() * sw; }}
        if (f.x > sw) f.x = 0;
        if (f.x < 0) f.x = sw;
      }}
      sCtx.fill();
      requestAnimationFrame(drawSnow);
    }}
    drawSnow();

    // Салют после таймера
    function startFireworks() {{
      const fwCanvas = document.getElementById("fireworks");
      const fCtx = fwCanvas.getContext("2d");
      let fw, fh;
      function resizeFw() {{
        fw = fwCanvas.width = window.innerWidth;
        fh = fwCanvas.height = window.innerHeight;
      }}
      resizeFw();
      window.addEventListener("resize", resizeFw);

      const particles = [];
      const colors = ["#f4c95d", "#ff6b8b", "#ffffff", "#72efdd", "#ffb3c6"];

      function burst() {{
        const cx = Math.random() * fw * 0.8 + fw * 0.1;
        const cy = Math.random() * fh * 0.45 + fh * 0.08;
        const color = colors[Math.floor(Math.random() * colors.length)];
        for (let i = 0; i < 42; i++) {{
          const angle = (Math.PI * 2 * i) / 42;
          const speed = Math.random() * 3.8 + 1.4;
          particles.push({{
            x: cx, y: cy,
            vx: Math.cos(angle) * speed,
            vy: Math.sin(angle) * speed,
            alpha: 1,
            color: color
          }});
        }}
      }}

      burst();
      setInterval(burst, 1400);

      function drawFw() {{
        fCtx.clearRect(0, 0, fw, fh);
        for (let i = particles.length - 1; i >= 0; i--) {{
          const p = particles[i];
          p.x += p.vx;
          p.y += p.vy;
          p.vy += 0.04;
          p.alpha -= 0.014;
          if (p.alpha <= 0) {{
            particles.splice(i, 1);
            continue;
          }}
          fCtx.globalAlpha = p.alpha;
          fCtx.fillStyle = p.color;
          fCtx.beginPath();
          fCtx.arc(p.x, p.y, 2.5, 0, Math.PI * 2);
          fCtx.fill();
        }}
        fCtx.globalAlpha = 1;
        requestAnimationFrame(drawFw);
      }}
      drawFw();
    }}
    // Счётчик времени вместе
    const startDate = new Date("{START_DATE}").getTime();
    function updateTogether() {{
      const diff = Math.max(0, Date.now() - startDate);
      const d = Math.floor(diff / (1000 * 60 * 60 * 24));
      const h = Math.floor((diff / (1000 * 60 * 60)) % 24);
      const m = Math.floor((diff / (1000 * 60)) % 60);
      const s = Math.floor((diff / 1000) % 60);
      document.getElementById("t-days").textContent = String(d).padStart(2, "0");
      document.getElementById("t-hours").textContent = String(h).padStart(2, "0");
      document.getElementById("t-minutes").textContent = String(m).padStart(2, "0");
      document.getElementById("t-seconds").textContent = String(s).padStart(2, "0");
    }}
    updateTogether();
    setInterval(updateTogether, 1000);

    // Кнопка «Я скучаю» + сердечки
    const missMessages = [
      {miss_messages_js}
    ];
    let lastMiss = -1;
    function sendHug() {{
      let idx = Math.floor(Math.random() * missMessages.length);
      if (missMessages.length > 1 && idx === lastMiss) idx = (idx + 1) % missMessages.length;
      lastMiss = idx;
      document.getElementById("miss-text").textContent = missMessages[idx];

      const icons = ["❤️", "💖", "🤗", "💕", "😘"];
      for (let i = 0; i < 14; i++) {{
        const el = document.createElement("span");
        el.className = "heart-burst";
        el.textContent = icons[Math.floor(Math.random() * icons.length)];
        el.style.left = (window.innerWidth * 0.5 + (Math.random() * 140 - 70)) + "px";
        el.style.top = (window.innerHeight * 0.6 + (Math.random() * 60 - 30)) + "px";
        el.style.setProperty("--dx", (Math.random() * 180 - 90) + "px");
        document.body.appendChild(el);
        setTimeout(() => el.remove(), 1800);
      }}
    }}
  </script>
</body>
</html>
"""

# ---------- 2. СТРАНИЦА С ВИДЕО-ЭДИТОМ (edit.html) ----------
edit_html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(VIDEO_TITLE)}</title>
  {FONTS_LINK}
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      font-family: "Montserrat", sans-serif;
      color: #f8f5f0;
      background: radial-gradient(circle at top, #1f325c 0%, #0b132b 58%, #070b18 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 28px 16px 40px;
    }}

    h1 {{
      font-family: "Marck Script", cursive;
      font-size: clamp(2.2rem, 6vw, 3.3rem);
      font-weight: 400;
      color: #f4c95d;
      margin: 0 0 8px;
      text-align: center;
      text-shadow: 0 0 18px rgba(244, 201, 93, 0.4);
    }}

    .subtitle {{
      color: #cbd5e1;
      margin: 0 0 24px;
      text-align: center;
      font-size: 0.98rem;
    }}

    /* Новогодняя светящаяся рамка */
    .video-frame {{
      position: relative;
      width: 100%;
      max-width: 440px;
      padding: 14px;
      border-radius: 26px;
      background: linear-gradient(135deg, #f4c95d, #d97706, #ff6b8b, #f4c95d);
      box-shadow:
        0 0 28px rgba(244, 201, 93, 0.35),
        0 0 55px rgba(255, 107, 139, 0.18),
        0 20px 50px rgba(0, 0, 0, 0.55);
    }}

    .video-inner {{
      background: #0b132b;
      border-radius: 16px;
      overflow: hidden;
      border: 2px solid rgba(255, 243, 176, 0.4);
    }}

    video {{
      display: block;
      width: 100%;
      max-height: 72vh;
      background: #000;
    }}

    .lights {{
      display: flex;
      justify-content: space-around;
      padding: 8px 6px 2px;
      font-size: 1.05rem;
      letter-spacing: 2px;
    }}

    .back-btn {{
      display: inline-block;
      margin-top: 26px;
      text-decoration: none;
      padding: 12px 26px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(244, 201, 93, 0.45);
      color: #f8f5f0;
      font-weight: 600;
      transition: transform 0.2s ease, background 0.2s ease;
    }}

    .back-btn:hover {{
      background: rgba(244, 201, 93, 0.2);
      transform: translateY(-2px);
    }}
  </style>
</head>
<body>
  <h1>{html.escape(VIDEO_TITLE)}</h1>
  <p class="subtitle">{html.escape(VIDEO_CAPTION)}</p>

  <div class="video-frame">
    <div class="video-inner">
      <video src="videos/{html.escape(VIDEO_FILE)}" controls playsinline></video>
    </div>
    <div class="lights">✨ 🎄 ⭐ ❄️ 🎁 ⭐ 🎄 ✨</div>
  </div>

  <a class="back-btn" href="index.html">← Назад на главную</a>
</body>
</html>
"""

# ---------- 3. СТРАНИЦА СО «СТРАШНОЙ» ФОТКОЙ (scary.html) ----------
scary_html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(SCARY_TITLE)}</title>
  {FONTS_LINK}
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      font-family: "Montserrat", sans-serif;
      color: #fff;
      background: #050507;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 20px 16px 36px;
      overflow: hidden;
      animation: bgFlash 0.6s ease-out 1;
    }}

    @keyframes bgFlash {{
      0% {{ background: #6b0000; }}
      50% {{ background: #1a0000; }}
      100% {{ background: #050507; }}
    }}

    @keyframes shakePop {{
      0% {{ transform: scale(0.35) rotate(-4deg); opacity: 0; }}
      25% {{ transform: scale(1.06) rotate(3deg); opacity: 1; }}
      45% {{ transform: scale(0.97) rotate(-3deg); }}
      65% {{ transform: scale(1.03) rotate(2deg); }}
      85% {{ transform: scale(0.99) rotate(-1deg); }}
      100% {{ transform: scale(1) rotate(0deg); }}
    }}

    h1 {{
      font-family: "Playfair Display", serif;
      font-size: clamp(1.8rem, 5vw, 2.8rem);
      color: #ff4d6d;
      margin: 0 0 14px;
      text-align: center;
      text-shadow: 0 0 22px rgba(255, 77, 109, 0.7);
    }}

    .scary-img {{
      max-width: min(92vw, 560px);
      max-height: 68vh;
      width: auto;
      height: auto;
      border-radius: 16px;
      border: 3px solid rgba(255, 77, 109, 0.6);
      box-shadow: 0 0 45px rgba(255, 0, 50, 0.35);
      animation: shakePop 0.75s cubic-bezier(0.22, 1, 0.36, 1) forwards;
    }}

    p {{
      margin: 14px 0 0;
      color: #cbd5e1;
      text-align: center;
      font-size: 1rem;
    }}

    .back-btn {{
      display: inline-block;
      margin-top: 20px;
      text-decoration: none;
      padding: 12px 26px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.28);
      color: #fff;
      font-weight: 600;
      transition: transform 0.2s ease, background 0.2s ease;
    }}

    .back-btn:hover {{
      background: rgba(255, 77, 109, 0.25);
      transform: translateY(-2px);
    }}
  </style>
</head>
<body>
  <h1>{html.escape(SCARY_TITLE)}</h1>
  <img class="scary-img" src="Photos/{html.escape(SCARY_FILE)}" alt="Сюрприз">
  <p>{html.escape(SCARY_CAPTION)}</p>
  <a class="back-btn" href="index.html">← Фух, назад на главную</a>
</body>
</html>
"""
# ---------- 4. ФИНАЛЬНАЯ СТРАНИЦА (love.html) ----------
love_html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(LOVE_TITLE)}</title>
  {FONTS_LINK}
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      font-family: "Montserrat", sans-serif;
      color: #fff;
      background: radial-gradient(circle at top, #2a183b 0%, #0b132b 60%, #070b18 100%);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 28px 16px 40px;
      text-align: center;
    }}

    h1 {{
      font-family: "Playfair Display", serif;
      font-size: clamp(3rem, 10vw, 5.5rem);
      font-weight: 700;
      margin: 0 0 24px;
      background: linear-gradient(90deg, #fff3b0, #ff6b8b, #f4c95d, #fff3b0);
      background-size: 250% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      animation: shimmer 4s linear infinite;
      filter: drop-shadow(0 0 24px rgba(255, 107, 139, 0.45));
    }}

    @keyframes shimmer {{
      to {{ background-position: 250% center; }}
    }}

    .love-img {{
      max-width: min(92vw, 460px);
      max-height: 62vh;
      width: auto;
      height: auto;
      border-radius: 22px;
      border: 3px solid rgba(255, 107, 139, 0.65);
      box-shadow: 0 0 40px rgba(255, 107, 139, 0.35), 0 20px 50px rgba(0, 0, 0, 0.5);
    }}

    .back-btn {{
      display: inline-block;
      margin-top: 26px;
      text-decoration: none;
      padding: 12px 26px;
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 107, 139, 0.5);
      color: #fff;
      font-weight: 600;
      transition: transform 0.2s ease, background 0.2s ease;
    }}

    .back-btn:hover {{
      background: rgba(255, 107, 139, 0.25);
      transform: translateY(-2px);
    }}
  </style>
</head>
<body>
  <h1>{html.escape(LOVE_TITLE)}</h1>
  <img class="love-img" src="Photos/{html.escape(LOVE_PHOTO_FILE)}" alt="I love you">
  <a class="back-btn" href="index.html">← Назад на главную</a>
</body>
</html>
"""
with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)
with open("edit.html", "w", encoding="utf-8") as f:
    f.write(edit_html)
with open("scary.html", "w", encoding="utf-8") as f:
    f.write(scary_html)
with open("love.html", "w", encoding="utf-8") as f:
    f.write(love_html)

print("Готово! Созданы файлы: index.html, edit.html и scary.html.")