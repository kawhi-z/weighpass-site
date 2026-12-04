(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.WeighPassEngine = factory();
  }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  const LANGUAGES = [
    { code: "en", label: "English", nativeName: "English" },
    { code: "es", label: "Español", nativeName: "Español" },
    { code: "pa", label: "ਪੰਜਾਬੀ", nativeName: "ਪੰਜਾਬੀ (Punjabi)" },
    { code: "ru", label: "Русский", nativeName: "Русский" },
    { code: "zh", label: "中文", nativeName: "中文" },
  ];

  const UI_STRINGS = {
    en: {
      eyebrow: "2026 FMCSA 49 CFR § 391.11(b)(2) · ANDROID & IPHONE · FREE 60-SEC CHECK",
      heroTitle: "Are You at Risk of a DOT English Out-of-Service Order?",
      heroSub: "Test yourself against 5 real US weigh-station & CDL Air Brakes prompts in 60 seconds—no translation apps allowed. Get instant debriefs in your native language.",
      startBtn: "Start 60-Sec Roadside Check →",
      listenBtn: "🔊 Hear Trooper Radio",
      nextBtn: "Next Question →",
      finishBtn: "See My DOT Readiness Score →",
      retakeBtn: "Retake 60-Sec Check",
      whatsappBtn: "📲 Share Score to WhatsApp Trucker Group",
      copyShareBtn: "📋 Copy Result for Facebook / Telegram",
      passTitle: "PASS · ROADSIDE READY",
      passDesc: "You hit the core English facts, ELD/BOL details, and auto-fail Air Brakes PSI thresholds.",
      borderTitle: "BORDERLINE · OOS WARNING",
      borderDesc: "One mistake on a highway sign, BOL, or Air Brakes PSI number can still trigger a citation or Out-of-Service hold.",
      failTitle: "HIGH RISK OF OUT-OF-SERVICE (OOS)",
      failDesc: "Under 49 CFR § 391.11(b)(2), inspectors cannot allow a driver to continue if roadside English answers or Air Brakes numbers fail.",
      coachingLabel: "Native-Language Coaching Debrief:",
      webPassTitle: "Unlock All 20 US Weigh Stations + Full Audio Trooper Drills",
      webPassBadge: "WORKS ON ANDROID CHROME & IPHONE · 0% APP STORE MARKUP",
      pass90Title: "90-Day Roadside & CDL Pass",
      pass90Price: "$39.99",
      pass90Note: "One-time payment · No auto-renew · Works on Android & iOS",
      pass90Cta: "Unlock 90-Day Pass ($39.99) →",
      fleetTitle: "Fleet / CDL School 10-Driver Pack",
      fleetPrice: "$199/yr",
      fleetNote: "10 driver seats + Compliance Invoice for carrier/employer budgets",
      fleetCta: "Get 10-Driver Fleet Pack ($199/yr) →",
      invoiceToggle: "Need an official compliance training invoice for employer reimbursement?",
      invoiceBtn: "Generate & Print PDF Reimbursement Invoice",
    },
    es: {
      eyebrow: "NORMA FMCSA 49 CFR § 391.11(b)(2) · ANDROID Y IPHONE · TEST GRATIS 60 SEG",
      heroTitle: "¿Corre Riesgo de Quedar Fuera de Servicio (OOS) por Inglés DOT?",
      heroSub: "Pruébese en 60 segundos con 5 preguntas reales de báscula DOT y frenos de aire CDL—sin traductor. Reciba explicación inmediata en español.",
      startBtn: "Iniciar Test Gratis de 60 Seg →",
      listenBtn: "🔊 Escuchar Radio del Oficial",
      nextBtn: "Siguiente Pregunta →",
      finishBtn: "Ver Mi Resultado DOT →",
      retakeBtn: "Repetir Test de 60 Seg",
      whatsappBtn: "📲 Compartir en Grupo de WhatsApp",
      copyShareBtn: "📋 Copiar Resultado para Facebook",
      passTitle: "APROBADO · LISTO EN BÁSCULA",
      passDesc: "Respondió correctamente los datos de carga, ELD, señales y los números obligatorios de frenos de aire.",
      borderTitle: "EN EL LÍMITE · ALERTA DE MULTA",
      borderDesc: "Un solo error en señales luminosas, BOL o PSI de frenos de aire puede provocar retención Fuera de Servicio.",
      failTitle: "ALTO RIESGO DE FUERA DE SERVICIO (OOS)",
      failDesc: "Bajo 49 CFR § 391.11(b)(2), el oficial no permite usar Google Translate y puede detener el camión de inmediato.",
      coachingLabel: "Explicación Paso a Paso en Español:",
      webPassTitle: "Desbloquee las 20 Básculas de EE. UU. y Simulacro por Voz",
      webPassBadge: "FUNCIONA EN ANDROID CHROME Y IPHONE · PAGO ÚNICO",
      pass90Title: "Pase Completo de 90 Días",
      pass90Price: "$39.99",
      pass90Note: "Pago único · Sin renovación automática · Android y iOS",
      pass90Cta: "Obtener Pase 90 Días ($39.99) →",
      fleetTitle: "Paquete Flota / Escuela CDL (10 Choferes)",
      fleetPrice: "$199/año",
      fleetNote: "10 accesos + Factura oficial de cumplimiento para reembolso",
      fleetCta: "Paquete 10 Choferes ($199/año) →",
      invoiceToggle: "¿Necesita factura oficial de capacitación para reembolso de su empresa?",
      invoiceBtn: "Generar e Imprimir Factura PDF",
    },
    pa: {
      eyebrow: "2026 FMCSA 49 CFR § 391.11(b)(2) · ANDROID ਤੇ IPHONE · 60-ਸਕਿੰਟ ਮੁਫ਼ਤ ਟੈਸਟ",
      heroTitle: "ਕੀ ਤੁਸੀਂ DOT ਅੰਗਰੇਜ਼ੀ ਜਾਂਚ ਵਿੱਚ Out-of-Service (OOS) ਹੋਣ ਦੇ ਖ਼ਤਰੇ ਵਿੱਚ ਹੋ?",
      heroSub: "60 ਸਕਿੰਟਾਂ ਵਿੱਚ 5 ਅਸਲੀ US ਵੇਅ-ਸਟੇਸ਼ਨ ਅਤੇ CDL ਏਅਰ ਬ੍ਰੇਕ ਸਵਾਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ—ਬਿਨਾਂ Google Translate ਦੇ। ਪੰਜਾਬੀ ਵਿੱਚ ਤੁਰੰਤ ਗਾਈਡ ਲਓ।",
      startBtn: "60-ਸਕਿੰਟ ਟੈਸਟ ਸ਼ੁਰੂ ਕਰੋ →",
      listenBtn: "🔊 ਅਫ਼ਸਰ ਦੀ ਰੇਡੀਓ ਆਵਾਜ਼ ਸੁਣੋ",
      nextBtn: "ਅਗਲਾ ਸਵਾਲ →",
      finishBtn: "ਮੇਰਾ DOT ਸਕੋਰ ਵੇਖੋ →",
      retakeBtn: "ਦੁਬਾਰਾ ਟੈਸਟ ਦਿਓ",
      whatsappBtn: "📲 WhatsApp ਟਰੱਕਰ ਗਰੁੱਪ ਵਿੱਚ ਸ਼ੇਅਰ ਕਰੋ",
      copyShareBtn: "📋 Facebook ਲਈ ਨਤੀਜਾ ਕਾਪੀ ਕਰੋ",
      passTitle: "PASS · ਤੁਸੀਂ ਵੇਅ-ਸਟੇਸ਼ਨ ਲਈ ਤਿਆਰ ਹੋ",
      passDesc: "ਤੁਸੀਂ ਅੰਗਰੇਜ਼ੀ ਸਵਾਲ, ELD ਘੰਟੇ, ਸਾਈਨ ਬੋਰਡ ਅਤੇ Air Brakes PSI ਨੰਬਰ ਸਹੀ ਦੱਸੇ।",
      borderTitle: "ਖ਼ਤਰੇ ਦੇ ਨੇੜੇ · OOS ਚੇਤਾਵਨੀ",
      borderDesc: "ਸਾਈਨ ਬੋਰਡ ਜਾਂ Air Brakes PSI ਨੰਬਰ ਦੀ ਇੱਕ ਗਲਤੀ ਵੀ ਟਿਕਟ ਜਾਂ Out-of-Service ਕਰਵਾ ਸਕਦੀ ਹੈ।",
      failTitle: "OUT-OF-SERVICE (OOS) ਦਾ ਵੱਡਾ ਖ਼ਤਰਾ",
      failDesc: "49 CFR § 391.11(b)(2) ਤਹਿਤ ਅਫ਼ਸਰ ਫ਼ੋਨ 'ਤੇ ਅਨੁਵਾਦ ਐਪ ਵਰਤਣ ਦੀ ਇਜਾਜ਼ਤ ਨਹੀਂ ਦਿੰਦੇ।",
      coachingLabel: "ਪੰਜਾਬੀ ਵਿੱਚ ਸਹੀ ਜਵਾਬ ਦੀ ਸਮਝ:",
      webPassTitle: "ਸਾਰੇ 20 US ਵੇਅ-ਸਟੇਸ਼ਨ ਅਤੇ ਵੌਇਸ ਪ੍ਰੈਕਟਿਸ ਅਨਲੌਕ ਕਰੋ",
      webPassBadge: "ANDROID CHROME ਅਤੇ IPHONE 'ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ",
      pass90Title: "90-ਦਿਨਾਂ ਦਾ ਪੂਰਾ ਪਾਸ",
      pass90Price: "$39.99",
      pass90Note: "ਸਿਰਫ਼ ਇੱਕ ਵਾਰ ਭੁਗਤਾਨ · ਕੋਈ ਆਟੋ-ਰੀਨਿਊ ਨਹੀਂ",
      pass90Cta: "90-ਦਿਨਾਂ ਦਾ ਪਾਸ ਲਓ ($39.99) →",
      fleetTitle: "CDL ਸਕੂਲ / ਫਲੀਟ 10-ਡਰਾਈਵਰ ਪੈਕ",
      fleetPrice: "$199/ਸਾਲ",
      fleetNote: "10 ਡਰਾਈਵਰ ਸੀਟਾਂ + ਕੰਪਨੀ ਰੀਇੰਬਰਸਮੈਂਟ ਇਨਵੌਇਸ",
      fleetCta: "10-ਡਰਾਈਵਰ ਪੈਕ ਲਓ ($199/ਸਾਲ) →",
      invoiceToggle: "ਕੀ ਤੁਹਾਨੂੰ ਕੰਪਨੀ ਤੋਂ ਪੈਸੇ ਵਾਪਸ ਲੈਣ ਲਈ Compliance Invoice ਚਾਹੀਦੀ ਹੈ?",
      invoiceBtn: "PDF ਇਨਵੌਇਸ ਬਣਾਓ ਅਤੇ ਪ੍ਰਿੰਟ ਕਰੋ",
    },
    ru: {
      eyebrow: "2026 FMCSA 49 CFR § 391.11(b)(2) · ANDROID И IPHONE · БЕСПЛАТНЫЙ ТЕСТ 60 СЕК",
      heroTitle: "Грозит ли вам Out-of-Service (OOS) на весах из-за английского DOT?",
      heroSub: "Проверьте себя за 60 секунд на 5 реальных вопросах инспектора DOT и тесте Air Brakes — без переводчика. Разбор ошибок на русском языке.",
      startBtn: "Начать 60-сек проверку →",
      listenBtn: "🔊 Прослушать рацию инспектора",
      nextBtn: "Следующий вопрос →",
      finishBtn: "Увидеть мой результат DOT →",
      retakeBtn: "Пройти тест снова",
      whatsappBtn: "📲 Отправить в WhatsApp группу дальнобойщиков",
      copyShareBtn: "📋 Скопировать для Facebook / Telegram",
      passTitle: "СДАНО · ГОТОВ К ВЕСАМ",
      passDesc: "Вы точно назвали данные BOL, лимиты ELD, дорожные знаки и критические цифры Air Brakes PSI.",
      borderTitle: "ПОГРАНИЧНЫЙ УРОВЕНЬ · РИСК ШТРАФА",
      borderDesc: "Любая ошибка в знаках VMS или параметрах Air Brakes может привести к запрету движения (OOS).",
      failTitle: "ВЫСОКИЙ РИСК OUT-OF-SERVICE (OOS)",
      failDesc: "По правилу 49 CFR § 391.11(b)(2) инспектор запрещает использовать Google Translate при проверке на весах.",
      coachingLabel: "Подсказка и разбор на русском языке:",
      webPassTitle: "Откройте все 20 весовых станций США и голосовой тренажёр",
      webPassBadge: "РАБОТАЕТ В ANDROID CHROME И НА IPHONE",
      pass90Title: "Полный доступ на 90 дней",
      pass90Price: "$39.99",
      pass90Note: "Разовый платёж · Без автопродления · Android и iOS",
      pass90Cta: "Открыть доступ 90 дней ($39.99) →",
      fleetTitle: "Пакет для автопарка / CDL школы (10 водителей)",
      fleetPrice: "$199/год",
      fleetNote: "10 мест + официальный инвойс для отчётности компании",
      fleetCta: "Взять пакет на 10 водителей ($199/год) →",
      invoiceToggle: "Нужен официальный инвойс для возмещения работодателем?",
      invoiceBtn: "Сформировать и распечатать PDF-инвойс",
    },
    zh: {
      eyebrow: "2026 FMCSA 49 CFR § 391.11(b)(2) · 支持安卓 & 苹果手机 · 60 秒免费自测",
      heroTitle: "你过磅房会被 DOT 英语抽查直接判停运（Out-of-Service）吗？",
      heroSub: "60 秒实测 5 道真实美国磅房路检 & CDL 气刹必考题——严禁使用翻译软件，做完立刻用中文拆解每一个扣分陷阱。",
      startBtn: "开始 60 秒路检自测 →",
      listenBtn: "🔊 播放警员电台语音",
      nextBtn: "下一题 →",
      finishBtn: "生成我的 DOT 合规体检报告 →",
      retakeBtn: "重新测一次",
      whatsappBtn: "📲 一键转发到 WhatsApp / 车友群",
      copyShareBtn: "📋 复制战绩发微信群 / Facebook",
      passTitle: "通过 · 具备过磅英语实战能力",
      passDesc: "你准确说出了提单（BOL）、ELD 工时、电子路牌含义及 CDL 气刹一票否决气压值。",
      borderTitle: "擦边过关 · 仍有被罚/扣车风险",
      borderDesc: "路检时只要答错一道发光路牌或漏报气刹 PSI 数值，就可能吃罚单甚至被判停运。",
      failTitle: "高危停运风险（HIGH RISK OF OOS）",
      failDesc: "根据 49 CFR § 391.11(b)(2)，路检严禁打开谷歌翻译，答不上来当场即可被判 Out-of-Service。",
      coachingLabel: "中文教练复盘与高分标准回答：",
      webPassTitle: "解锁全美 20 个真实磅房 + AI 警员全语音实战训练",
      webPassBadge: "安卓手机 Chrome 浏览器直接用 · 零苹果税加价",
      pass90Title: "90 天路检与 CDL 通关通票",
      pass90Price: "$39.99",
      pass90Note: "一次性买断不自动续费 · 安卓/苹果通用",
      pass90Cta: "购买 90 天通票 ($39.99) →",
      fleetTitle: "车队 / CDL 驾校 10 人合规包",
      fleetPrice: "$199/年",
      fleetNote: "含 10 个司机席位 + 可交公司安全官报销的正规发票",
      fleetCta: "购买 10 人车队包 ($199/年) →",
      invoiceToggle: "需要公司/车队报销用的正规合规培训发票（Compliance Invoice）？",
      invoiceBtn: "立即生成并打印 PDF 合规发票",
    },
  };

  function getStrings(lang) {
    return UI_STRINGS[lang] || UI_STRINGS.en;
  }

  function scoreQuiz(questions, answersMap) {
    let correctCount = 0;
    const feedback = [];
    for (const q of questions) {
      const pickedId = answersMap[q.id];
      const pickedOpt = q.options.find((o) => o.id === pickedId) || null;
      const rightOpt = q.options.find((o) => o.correct);
      const isCorrect = Boolean(pickedOpt && pickedOpt.correct);
      if (isCorrect) correctCount += 1;
      feedback.push({
        questionId: q.id,
        stage: q.stage,
        isCorrect: isCorrect,
        pickedText: pickedOpt ? pickedOpt.text : "(Skipped)",
        correctText: rightOpt ? rightOpt.text : "",
        coaching: q.coaching || {},
      });
    }
    const total = questions.length || 1;
    const pct = Math.round((correctCount / total) * 100);
    let verdictKey = "fail";
    let oosRisk = "HIGH";
    if (correctCount === total) {
      verdictKey = "pass";
      oosRisk = "LOW";
    } else if (correctCount >= Math.ceil(total * 0.6)) {
      verdictKey = "border";
      oosRisk = "MODERATE";
    }
    return {
      score: correctCount,
      total: total,
      pct: pct,
      verdictKey: verdictKey,
      oosRisk: oosRisk,
      feedback: feedback,
    };
  }

  function buildShareText(lang, result, pageUrl) {
    const defaultUrl =
      lang && lang !== "en"
        ? `https://weighpass.krisfun.com/elp-check/${lang}/`
        : "https://weighpass.krisfun.com/elp-check/";
    const base = pageUrl || defaultUrl;
    if (lang === "es") {
      return `Acabo de hacer la prueba rápida de inglés DOT (49 CFR § 391.11) + Frenos de Aire CDL: ${result.score}/${result.total} (${result.pct}%). Pruébala gratis en tu celular sin traductor: ${base}`;
    }
    if (lang === "pa") {
      return `ਮੈਂ ਹੁਣੇ 60-ਸਕਿੰਟ ਵਾਲਾ DOT ਅੰਗਰੇਜ਼ੀ (49 CFR § 391.11) ਤੇ Air Brakes ਟੈਸਟ ਦਿੱਤਾ: ${result.score}/${result.total} (${result.pct}%). Android 'ਤੇ ਮੁਫ਼ਤ ਚੈੱਕ ਕਰੋ: ${base}`;
    }
    if (lang === "ru") {
      return `Прошёл 60-секундный тест английского DOT (49 CFR § 391.11) + Air Brakes: ${result.score}/${result.total} (${result.pct}%). Проверь себя бесплатно: ${base}`;
    }
    if (lang === "zh") {
      return `刚测完 2026 美国 DOT 英语路检（49 CFR § 391.11）+ 气刹 60 秒自测：得分 ${result.score}/${result.total} (${result.pct}%)！安卓/苹果免安装直接测：${base}`;
    }
    return `Just took the 60-sec 2026 DOT English (49 CFR § 391.11) & CDL Air Brakes check: ${result.score}/${result.total} (${result.pct}%). Test yourself free: ${base}`;
  }

  function buildInvoiceData(input) {
    const company = (input.companyName || "Independent Carrier / Owner-Operator").trim();
    const usdot = (input.usdot || "N/A").trim();
    const driver = (input.driverName || "Commercial Driver").trim();
    const planType = input.planType === "fleet10" ? "fleet10" : "pass90";
    const amount = planType === "fleet10" ? "$199.00 USD" : "$39.99 USD";
    const desc =
      planType === "fleet10"
        ? "WeighPass 10-Driver Fleet / CDL School Compliance Pack (12 Months) — 49 CFR § 391.11(b)(2) Roadside English & CDL Air Brakes Readiness"
        : "WeighPass 90-Day Individual Commercial Driver Pass — 49 CFR § 391.11(b)(2) Roadside English, MUTCD Signs & CDL Air Brakes Readiness";
    const invNum = "WP-" + (input.dateStr || "2026-12-04").replace(/[^0-9]/g, "") + "-" + String(Math.floor(1000 + (driver.length * 137) % 8999));

    return {
      invoiceNumber: invNum,
      date: input.dateStr || "2026-12-04",
      companyName: company,
      usdot: usdot,
      driverName: driver,
      description: desc,
      amount: amount,
      regulationRef: "49 CFR § 391.11(b)(2) · 49 CFR § 395.3 · CDL Air Brakes 49 CFR § 393",
    };
  }

  return {
    LANGUAGES: LANGUAGES,
    UI_STRINGS: UI_STRINGS,
    getStrings: getStrings,
    scoreQuiz: scoreQuiz,
    buildShareText: buildShareText,
    buildInvoiceData: buildInvoiceData,
  };
});
