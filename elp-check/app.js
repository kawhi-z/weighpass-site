(function () {
  "use strict";

  const Engine = window.WeighPassEngine;
  const Data = window.WEIGHPASS_ELP_DATA || { questions: [], stations: [] };
  const Config = window.WEIGHPASS_CONFIG || {};
  const questions = Data.questions || [];

  let currentLang = "es";
  let currentIdx = 0;
  let answers = {};
  let quizStarted = false;
  let gaugePsi = 120;

  const langBar = document.getElementById("langBar");
  const startBtn = document.getElementById("startBtn");
  const quizSection = document.getElementById("quizSection");
  const resultsSection = document.getElementById("resultsSection");
  const stageLabel = document.getElementById("stageLabel");
  const stationLabel = document.getElementById("stationLabel");
  const progressFill = document.getElementById("progressFill");
  const badgePill = document.getElementById("badgePill");
  const promptText = document.getElementById("promptText");
  const visualCard = document.getElementById("visualCard");
  const optionsList = document.getElementById("optionsList");
  const coachBox = document.getElementById("coachBox");
  const listenBtn = document.getElementById("listenBtn");
  const nextBtn = document.getElementById("nextBtn");

  const verdictBanner = document.getElementById("verdictBanner");
  const resultFeedback = document.getElementById("resultFeedback");
  const whatsappBtn = document.getElementById("whatsappBtn");
  const copyShareBtn = document.getElementById("copyShareBtn");
  const copyFeedback = document.getElementById("copyFeedback");
  const retakeBtn = document.getElementById("retakeBtn");

  const pass90Btn = document.getElementById("pass90Btn");
  const fleet10Btn = document.getElementById("fleet10Btn");
  const invoiceCard = document.getElementById("invoiceCard");
  const invoiceSheet = document.getElementById("invoiceSheet");
  const toggleInvoiceBtn = document.getElementById("toggleInvoiceBtn");
  const genInvoiceBtn = document.getElementById("genInvoiceBtn");

  const checkoutModal = document.getElementById("checkoutModal");
  const checkoutCloseBtn = document.getElementById("checkoutCloseBtn");
  const checkoutPlanTitle = document.getElementById("checkoutPlanTitle");
  const checkoutIosLink = document.getElementById("checkoutIosLink");
  const androidReserveForm = document.getElementById("androidReserveForm");
  const androidReserveMsg = document.getElementById("androidReserveMsg");

  function track(name, props) {
    if (typeof window.WeighPassTrack === "function") {
      window.WeighPassTrack(name, props || {});
    }
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function playP25ChirpAndSpeak(text) {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (AudioCtx) {
        const ctx = new AudioCtx();
        const now = ctx.currentTime;
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = "sine";
        osc.frequency.setValueAtTime(1220, now);
        osc.frequency.setValueAtTime(1820, now + 0.055);
        gain.gain.setValueAtTime(0.14, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.14);
        osc.connect(gain);
        gain.connect(ctx.destination);
        osc.start(now);
        osc.stop(now + 0.14);
      }
    } catch (_) {}

    if ("speechSynthesis" in window && text) {
      window.speechSynthesis.cancel();
      const u = new SpeechSynthesisUtterance(text);
      u.lang = "en-US";
      u.rate = 0.98;
      u.pitch = 0.9;
      setTimeout(() => window.speechSynthesis.speak(u), 160);
    }
  }

  function renderLanguageBar() {
    langBar.innerHTML = Engine.LANGUAGES.map(
      (l) =>
        `<button type="button" class="lang-btn ${l.code === currentLang ? "active" : ""}" data-lang="${l.code}">${escapeHtml(l.nativeName)}</button>`
    ).join("");
  }

  function applyTranslations() {
    const s = Engine.getStrings(currentLang);
    document.documentElement.lang = currentLang === "zh" ? "zh-Hans" : currentLang;
    document.getElementById("heroEyebrow").textContent = s.eyebrow;
    document.getElementById("heroTitle").textContent = s.heroTitle;
    document.getElementById("heroSub").textContent = s.heroSub;
    startBtn.textContent = s.startBtn;
    listenBtn.textContent = s.listenBtn;
    retakeBtn.textContent = s.retakeBtn;
    whatsappBtn.textContent = s.whatsappBtn;
    copyShareBtn.textContent = s.copyShareBtn;
    document.getElementById("webPassTitle").textContent = s.webPassTitle;
    document.getElementById("webPassBadge").textContent = s.webPassBadge;
    document.getElementById("pass90Title").textContent = s.pass90Title;
    document.getElementById("pass90Price").textContent = s.pass90Price;
    document.getElementById("pass90Note").textContent = s.pass90Note;
    pass90Btn.textContent = s.pass90Cta;
    document.getElementById("fleetTitle").textContent = s.fleetTitle;
    document.getElementById("fleetPrice").textContent = s.fleetPrice;
    document.getElementById("fleetNote").textContent = s.fleetNote;
    fleet10Btn.textContent = s.fleetCta;
    toggleInvoiceBtn.textContent = s.invoiceToggle;
    genInvoiceBtn.textContent = s.invoiceBtn;

    if (quizStarted) renderQuestion();
    if (!resultsSection.classList.contains("hidden")) renderResults();
  }

  function renderGaugeSvg(psi) {
    const angle = -130 + ((Math.max(0, Math.min(150, psi)) / 150) * 260);
    const alarmOn = psi <= 60;
    const popOut = psi <= 45;
    return `
      <div class="gauge-panel">
        <svg width="160" height="140" viewBox="0 0 160 140" aria-label="Dual Air Brake PSI Gauge">
          <circle cx="80" cy="80" r="62" fill="#09080c" stroke="${alarmOn ? "#ef4444" : "#f59e0b"}" stroke-width="3"/>
          <path d="M 32 118 A 56 56 0 1 1 128 118" fill="none" stroke="#292524" stroke-width="9" stroke-linecap="round"/>
          <path d="M 32 118 A 56 56 0 0 1 48 42" fill="none" stroke="#ef4444" stroke-width="9" stroke-linecap="round"/>
          <g transform="rotate(${angle} 80 80)">
            <line x1="80" y1="86" x2="80" y2="30" stroke="#fbbf24" stroke-width="4" stroke-linecap="round"/>
          </g>
          <circle cx="80" cy="80" r="7" fill="#f8fafc"/>
          <text x="80" y="114" text-anchor="middle" fill="#f8fafc" font-size="14" font-family="monospace" font-weight="bold">${psi} PSI</text>
        </svg>
        <div style="flex:1;min-width:210px;">
          <div style="font-weight:800;margin-bottom:6px;">Interactive Air Brake PSI Lab</div>
          <div style="font-size:13px;color:var(--muted);margin-bottom:10px;">
            Low-Air Buzzer (≥60 PSI): <strong style="color:${alarmOn ? "#ef4444" : "#10b981"}">${alarmOn ? "ALARM ACTIVE" : "OK"}</strong> ·
            Spring Valves (20–45 PSI): <strong style="color:${popOut ? "#ef4444" : "#10b981"}">${popOut ? "POPPED OUT" : "PUSHED IN"}</strong>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button type="button" class="btn btn-dark" style="min-height:38px;padding:6px 12px;font-size:13px;" id="fanBrakeBtn">Fan Pedal (-15 PSI)</button>
            <button type="button" class="btn btn-dark" style="min-height:38px;padding:6px 12px;font-size:13px;" id="resetPsiBtn">Pump to 120 PSI</button>
          </div>
        </div>
      </div>
    `;
  }

  function renderVisualCard(q) {
    const d = q.cardData || {};
    if (q.cardType === "vms") {
      return `<div class="vms-board">${escapeHtml(d.topLine)}<br/>${escapeHtml(d.middleLine)}<br/>${escapeHtml(d.bottomLine)}</div>`;
    }
    if (q.cardType === "bol") {
      return `
        <div class="bol-grid">
          <div class="mini-stat"><div class="mini-stat-label">BOL #</div><div class="mini-stat-val mono">${escapeHtml(d.bol)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">Origin → Dest</div><div class="mini-stat-val">${escapeHtml(d.origin)} → ${escapeHtml(d.destination)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">Commodity</div><div class="mini-stat-val">${escapeHtml(d.commodity)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">Hazmat / ELD</div><div class="mini-stat-val">${escapeHtml(d.hazmat)} · ${escapeHtml(d.eldDrive)}</div></div>
        </div>
      `;
    }
    if (q.cardType === "eld") {
      return `
        <div class="eld-grid">
          <div class="mini-stat"><div class="mini-stat-label">Drive Left</div><div class="mini-stat-val mono">${escapeHtml(d.driveLeft)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">14h Window</div><div class="mini-stat-val mono">${escapeHtml(d.windowLeft)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">70h Cycle</div><div class="mini-stat-val mono">${escapeHtml(d.cycleLeft)}</div></div>
          <div class="mini-stat"><div class="mini-stat-label">Last Break</div><div class="mini-stat-val">${escapeHtml(d.lastBreak)}</div></div>
        </div>
      `;
    }
    if (q.cardType === "gauge") {
      return renderGaugeSvg(gaugePsi);
    }
    return "";
  }

  function renderQuestion() {
    const q = questions[currentIdx];
    if (!q) return;
    const s = Engine.getStrings(currentLang);
    const chosenId = answers[q.id];

    stageLabel.textContent = q.stage;
    stationLabel.textContent = q.station;
    progressFill.style.width = `${((currentIdx + 1) / questions.length) * 100}%`;
    badgePill.textContent = q.badge;
    promptText.textContent = q.prompt;
    visualCard.innerHTML = renderVisualCard(q);

    const fanBtn = document.getElementById("fanBrakeBtn");
    const resetPsiBtn = document.getElementById("resetPsiBtn");
    if (fanBtn) {
      fanBtn.addEventListener("click", () => {
        gaugePsi = Math.max(15, gaugePsi - 15);
        visualCard.innerHTML = renderVisualCard(q);
        renderQuestion();
      });
    }
    if (resetPsiBtn) {
      resetPsiBtn.addEventListener("click", () => {
        gaugePsi = 120;
        renderQuestion();
      });
    }

    optionsList.innerHTML = q.options
      .map((opt) => {
        let cls = "option-btn";
        if (chosenId) {
          if (opt.correct) cls += " selected-correct";
          else if (opt.id === chosenId && !opt.correct) cls += " selected-wrong";
        }
        return `<button type="button" class="${cls}" data-opt-id="${opt.id}">${escapeHtml(opt.text)}</button>`;
      })
      .join("");

    if (chosenId) {
      const tip = (q.coaching && (q.coaching[currentLang] || q.coaching.en)) || "";
      coachBox.classList.remove("hidden");
      coachBox.innerHTML = `<strong>${escapeHtml(s.coachingLabel)}</strong> ${escapeHtml(tip)}`;
      nextBtn.classList.remove("hidden");
      nextBtn.textContent = currentIdx === questions.length - 1 ? s.finishBtn : s.nextBtn;
    } else {
      coachBox.classList.add("hidden");
      nextBtn.classList.add("hidden");
    }
  }

  function renderResults() {
    const s = Engine.getStrings(currentLang);
    const res = Engine.scoreQuiz(questions, answers);

    let title = s.failTitle;
    let desc = s.failDesc;
    let cls = "verdict-fail";
    if (res.verdictKey === "pass") {
      title = s.passTitle;
      desc = s.passDesc;
      cls = "verdict-pass";
    } else if (res.verdictKey === "border") {
      title = s.borderTitle;
      desc = s.borderDesc;
      cls = "verdict-border";
    }

    verdictBanner.className = `verdict-banner ${cls}`;
    verdictBanner.innerHTML = `
      <div class="mono" style="font-size:13px;font-weight:800;">SCORE: ${res.score}/${res.total} (${res.pct}%) · OOS RISK: ${res.oosRisk}</div>
      <h2 style="margin:6px 0 8px;font-size:26px;">${escapeHtml(title)}</h2>
      <p style="margin:0;font-size:15.5px;">${escapeHtml(desc)}</p>
    `;

    resultFeedback.innerHTML = res.feedback
      .map((f) => {
        const tip = f.coaching[currentLang] || f.coaching.en || "";
        return `
          <div style="padding:14px;border-radius:14px;background:#110f16;border:1px solid ${f.isCorrect ? "#10b981" : "#ef4444"};margin-bottom:10px;">
            <div style="font-weight:800;color:${f.isCorrect ? "#34d399" : "#fca5a5"};margin-bottom:4px;">
              ${f.isCorrect ? "✅" : "❌"} ${escapeHtml(f.stage)}
            </div>
            <div style="font-size:14px;color:var(--ink-2);margin-bottom:6px;">
              <strong>Required English Callout:</strong> ${escapeHtml(f.correctText)}
            </div>
            <div style="font-size:14px;color:#fde68a;">
              <strong>${escapeHtml(s.coachingLabel)}</strong> ${escapeHtml(tip)}
            </div>
          </div>
        `;
      })
      .join("");

    const langShareUrl =
      currentLang === "en"
        ? "https://weighpass.krisfun.com/elp-check/"
        : `https://weighpass.krisfun.com/elp-check/${currentLang}/`;
    const shareMsg = Engine.buildShareText(currentLang, res, langShareUrl);
    whatsappBtn.href = `https://wa.me/?text=${encodeURIComponent(shareMsg)}`;
    copyShareBtn.onclick = async () => {
      track("web_elp_share_clicked", { channel: "copy", lang: currentLang });
      try {
        await navigator.clipboard.writeText(shareMsg);
        copyFeedback.textContent = "Copied! Paste into WhatsApp, Facebook, or WeChat.";
      } catch {
        copyFeedback.textContent = shareMsg;
      }
    };
    return res;
  }

  function openCheckout(planType) {
    const url =
      planType === "fleet10"
        ? Config.CHECKOUT_FLEET_10_URL || Config.STRIPE_FLEET_10_URL
        : Config.CHECKOUT_PASS_90D_URL || Config.STRIPE_PASS_90D_URL;
    if (url && /^https?:\/\//.test(url)) {
      track("web_checkout_clicked", {
        plan_type: planType,
        mode: "external_checkout",
        lang: currentLang,
      });
      window.open(url, "_blank", "noopener");
      return;
    }
    track("web_checkout_clicked", {
      plan_type: planType,
      mode: "ios_modal_fallback",
      lang: currentLang,
    });
    const s = Engine.getStrings(currentLang);
    checkoutPlanTitle.textContent = planType === "fleet10" ? `${s.fleetTitle} (${s.fleetPrice})` : `${s.pass90Title} (${s.pass90Price})`;
    checkoutIosLink.href = Config.IOS_APP_STORE_URL || "https://apps.apple.com/app/id6841892409";
    androidReserveMsg.textContent = "";
    checkoutModal.classList.add("open");
  }

  langBar.addEventListener("click", (ev) => {
    const btn = ev.target.closest("button[data-lang]");
    if (!btn) return;
    currentLang = btn.dataset.lang;
    renderLanguageBar();
    applyTranslations();
  });

  startBtn.addEventListener("click", () => {
    quizStarted = true;
    currentIdx = 0;
    answers = {};
    gaugePsi = 120;
    resultsSection.classList.add("hidden");
    quizSection.classList.remove("hidden");
    track("web_elp_check_started", { lang: currentLang });
    renderQuestion();
    quizSection.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  listenBtn.addEventListener("click", () => {
    const q = questions[currentIdx];
    if (q) playP25ChirpAndSpeak(q.prompt);
  });

  optionsList.addEventListener("click", (ev) => {
    const btn = ev.target.closest("button[data-opt-id]");
    if (!btn) return;
    const q = questions[currentIdx];
    if (!q) return;
    answers[q.id] = btn.dataset.optId;
    renderQuestion();
  });

  nextBtn.addEventListener("click", () => {
    if (currentIdx < questions.length - 1) {
      currentIdx += 1;
      renderQuestion();
    } else {
      quizSection.classList.add("hidden");
      resultsSection.classList.remove("hidden");
      const res = renderResults();
      track("web_elp_check_completed", {
        lang: currentLang,
        score: res.score,
        total: res.total,
        verdict_key: res.verdictKey,
        oos_risk: res.oosRisk,
      });
      resultsSection.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });

  whatsappBtn.addEventListener("click", () => {
    track("web_elp_share_clicked", { channel: "whatsapp", lang: currentLang });
  });

  retakeBtn.addEventListener("click", () => {
    startBtn.click();
  });

  pass90Btn.addEventListener("click", () => openCheckout("pass90"));
  fleet10Btn.addEventListener("click", () => openCheckout("fleet10"));
  checkoutCloseBtn.addEventListener("click", () => checkoutModal.classList.remove("open"));
  checkoutModal.addEventListener("click", (ev) => {
    if (ev.target === checkoutModal) checkoutModal.classList.remove("open");
  });

  androidReserveForm.addEventListener("submit", (ev) => {
    ev.preventDefault();
    const email = document.getElementById("reserveEmail").value.trim();
    const company = document.getElementById("reserveCompany").value.trim();
    track("web_android_waitlist_submitted", {
      lang: currentLang,
      plan_title: checkoutPlanTitle.textContent || "",
      has_company: Boolean(company),
    });
    const mailto = `mailto:${Config.SUPPORT_EMAIL || "support@krisfun.com"}?subject=${encodeURIComponent(
      "WeighPass Android / Fleet Web Pass Request"
    )}&body=${encodeURIComponent(`Email: ${email}\nCompany/Fleet: ${company}\nPlan: ${checkoutPlanTitle.textContent}`)}`;
    androidReserveMsg.innerHTML = `Saved! <a href="${mailto}" style="color:#fbbf24;">Tap here to email support@krisfun.com directly</a> for your Android Web Pass or Fleet / CDL School invoice.`;
  });

  toggleInvoiceBtn.addEventListener("click", () => {
    invoiceCard.classList.toggle("hidden");
    if (!invoiceCard.classList.contains("hidden")) {
      invoiceCard.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  });

  genInvoiceBtn.addEventListener("click", () => {
    const usdotVal = document.getElementById("invUsdot").value.trim();
    const planVal = document.getElementById("invPlan").value;
    track("web_invoice_generated", {
      lang: currentLang,
      plan_type: planVal,
      has_usdot: Boolean(usdotVal),
    });
    const inv = Engine.buildInvoiceData({
      companyName: document.getElementById("invCompany").value,
      usdot: usdotVal,
      driverName: document.getElementById("invDriver").value,
      planType: planVal,
      dateStr: new Date().toISOString().slice(0, 10),
    });
    invoiceSheet.classList.remove("hidden");
    invoiceSheet.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:12px;border-bottom:2px solid #111827;padding-bottom:12px;margin-bottom:14px;">
        <div>
          <div style="font-size:20px;font-weight:900;">WEIGHPASS COMPLIANCE TRAINING</div>
          <div style="font-size:12px;color:#4b5563;">Commercial Driver DOT English &amp; CDL Readiness Invoice</div>
        </div>
        <div style="text-align:right;font-family:monospace;font-size:13px;">
          <div><strong>Invoice #:</strong> ${escapeHtml(inv.invoiceNumber)}</div>
          <div><strong>Date:</strong> ${escapeHtml(inv.date)}</div>
        </div>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:16px;font-size:14px;">
        <div>
          <strong>Billed Carrier / Employer:</strong><br/>
          ${escapeHtml(inv.companyName)}<br/>
          USDOT #: ${escapeHtml(inv.usdot)}
        </div>
        <div>
          <strong>Driver / Trainee:</strong><br/>
          ${escapeHtml(inv.driverName)}
        </div>
      </div>
      <table style="width:100%;border-collapse:collapse;font-size:14px;margin-bottom:16px;">
        <thead>
          <tr style="background:#f3f4f6;">
            <th style="text-align:left;padding:8px;border:1px solid #d1d5db;">Training Program Description</th>
            <th style="text-align:right;padding:8px;border:1px solid #d1d5db;">Amount</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding:10px 8px;border:1px solid #d1d5db;">
              ${escapeHtml(inv.description)}<br/>
              <span style="font-size:12px;color:#4b5563;">Regulatory Scope: ${escapeHtml(inv.regulationRef)}</span>
            </td>
            <td style="text-align:right;padding:10px 8px;border:1px solid #d1d5db;font-weight:800;">${escapeHtml(inv.amount)}</td>
          </tr>
        </tbody>
      </table>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;" class="no-print">
        <span style="font-size:12.5px;color:#4b5563;">Submit to your carrier safety manager or tax preparer for compliance reimbursement.</span>
        <button type="button" class="btn btn-amber" onclick="window.print()" style="min-height:42px;padding:8px 16px;">Print / Save as PDF</button>
      </div>
    `;
  });

  // Respect ?lang= query first, then static page default window.WEIGHPASS_DEFAULT_LANG, else English
  const urlLang = new URLSearchParams(window.location.search).get("lang");
  const defaultPageLang = window.WEIGHPASS_DEFAULT_LANG;
  if (urlLang && Engine.LANGUAGES.some((l) => l.code === urlLang)) {
    currentLang = urlLang;
  } else if (defaultPageLang && Engine.LANGUAGES.some((l) => l.code === defaultPageLang)) {
    currentLang = defaultPageLang;
  } else {
    currentLang = "en";
  }
  renderLanguageBar();
  applyTranslations();
})();
