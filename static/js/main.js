/* =====================================================================
   AL HARAM SAFAR TOUR & TRAVELS — Interactive Client Script
   Handles: Animated Preloader, Hero & Haramain Cinema Reel, Golden
   Particles, Scroll Reveal, Mobile Menu, Service Prefill, FAQ Accordion,
   and Python-Backed Inquiry Form + Live WhatsApp Link.
   ===================================================================== */

(function () {
  "use strict";

  const scenes = Array.isArray(window.ALHARAM_SCENES) ? window.ALHARAM_SCENES : [];
  const waIntl = window.ALHARAM_WA_INTL || "919761817785";
  const brandName = window.ALHARAM_BRAND || "AL HARAM SAFAR TOUR & TRAVELS";

  /* -----------------------------------------------------------------
     1. Preloader (smooth exit after 1.15s or immediate click)
     ----------------------------------------------------------------- */
  const preloader = document.getElementById("preloader");
  function hidePreloader() {
    if (!preloader || preloader.classList.contains("hidden")) return;
    preloader.classList.add("hidden");
    setTimeout(() => preloader.remove(), 700);
  }
  if (preloader) {
    preloader.addEventListener("click", hidePreloader);
    window.addEventListener("load", () => setTimeout(hidePreloader, 750));
    setTimeout(hidePreloader, 1900); // Hard fallback
  }

  /* -----------------------------------------------------------------
     2. Sticky Header, Active Nav Link & Back-to-Top
     ----------------------------------------------------------------- */
  const header = document.getElementById("header");
  const backToTop = document.getElementById("backToTop");
  const navLinks = Array.from(document.querySelectorAll(".main-nav .nav-link"));
  const sections = navLinks
    .map((a) => document.querySelector(a.getAttribute("href")))
    .filter(Boolean);

  function onScroll() {
    const y = window.scrollY;
    if (header) header.classList.toggle("scrolled", y > 24);
    if (backToTop) backToTop.classList.toggle("show", y > 520);

    let currentId = "home";
    for (const sec of sections) {
      if (sec.getBoundingClientRect().top <= 140) currentId = sec.id;
    }
    navLinks.forEach((a) => {
      a.classList.toggle("active", a.getAttribute("href") === `#${currentId}`);
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (backToTop) {
    backToTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
  }

  /* -----------------------------------------------------------------
     3. Mobile Navigation Drawer
     ----------------------------------------------------------------- */
  const menuToggle = document.getElementById("menuToggle");
  const mobileDrawer = document.getElementById("mobileDrawer");
  if (menuToggle && mobileDrawer) {
    menuToggle.addEventListener("click", () => {
      const open = menuToggle.classList.toggle("open");
      menuToggle.setAttribute("aria-expanded", String(open));
      mobileDrawer.hidden = !open;
    });
    mobileDrawer.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        menuToggle.classList.remove("open");
        menuToggle.setAttribute("aria-expanded", "false");
        mobileDrawer.hidden = true;
      });
    });
  }

  /* -----------------------------------------------------------------
     4. Scroll Reveal Observer
     ----------------------------------------------------------------- */
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            io.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -24px 0px" }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("visible"));
  }

  /* -----------------------------------------------------------------
     5. Hero Animated Kaaba & Madinah Crossfade Slideshow
     ----------------------------------------------------------------- */
  const heroSlides = Array.from(document.querySelectorAll(".hero-slide"));
  const heroDots = Array.from(document.querySelectorAll(".hero-dot"));
  const heroLabel = document.getElementById("heroSceneLabel");
  let heroIdx = 0;
  let heroTimer = null;

  function setHeroSlide(idx) {
    if (!heroSlides.length) return;
    heroIdx = (idx + heroSlides.length) % heroSlides.length;
    heroSlides.forEach((el, i) => {
      if (i === heroIdx) {
        // Restart Ken Burns animation cleanly
        el.classList.remove("active");
        void el.offsetWidth;
        el.classList.add("active");
      } else {
        el.classList.remove("active");
      }
    });
    heroDots.forEach((dot, i) => dot.classList.toggle("active", i === heroIdx));
    if (heroLabel && scenes[heroIdx]) {
      heroLabel.textContent = `${scenes[heroIdx].title} — ${scenes[heroIdx].location}`;
    }
  }

  if (heroSlides.length > 1) {
    heroTimer = setInterval(() => setHeroSlide(heroIdx + 1), 6500);
    heroDots.forEach((dot) => {
      dot.addEventListener("click", () => {
        clearInterval(heroTimer);
        setHeroSlide(Number(dot.dataset.heroIdx || 0));
        heroTimer = setInterval(() => setHeroSlide(heroIdx + 1), 6500);
      });
    });
  }

  /* -----------------------------------------------------------------
     6. Ambient Golden Light Particles on Hero Canvas
     ----------------------------------------------------------------- */
  const canvas = document.getElementById("goldParticles");
  if (canvas && canvas.getContext) {
    const ctx = canvas.getContext("2d");
    let w = 0, h = 0;
    const count = window.innerWidth < 768 ? 22 : 46;
    const dots = [];

    function resize() {
      w = canvas.width = canvas.offsetWidth || window.innerWidth;
      h = canvas.height = canvas.offsetHeight || window.innerHeight;
    }
    resize();
    window.addEventListener("resize", resize);

    for (let i = 0; i < count; i++) {
      dots.push({
        x: Math.random() * w,
        y: Math.random() * h,
        r: Math.random() * 2.2 + 0.6,
        vx: (Math.random() - 0.5) * 0.25,
        vy: -Math.random() * 0.35 - 0.08,
        a: Math.random() * 0.55 + 0.2,
      });
    }

    function draw() {
      ctx.clearRect(0, 0, w, h);
      for (const d of dots) {
        d.x += d.vx;
        d.y += d.vy;
        if (d.y < -6) { d.y = h + 6; d.x = Math.random() * w; }
        if (d.x < -6) d.x = w + 6;
        if (d.x > w + 6) d.x = -6;
        ctx.beginPath();
        ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(241, 211, 126, ${d.a})`;
        ctx.fill();
      }
      requestAnimationFrame(draw);
    }
    if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      draw();
    }
  }

  /* -----------------------------------------------------------------
     7. Haramain Cinema Reel (Makkah & Madinah Video / Animated Player)
     ----------------------------------------------------------------- */
  const cinemaPlayer = document.getElementById("cinemaPlayer");
  const localVideo = document.getElementById("localHaramVideo");

  if (localVideo) {
    document.querySelectorAll("[data-video-src]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll("[data-video-src]").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        const src = btn.dataset.videoSrc;
        const mime = btn.dataset.videoMime || "video/mp4";
        localVideo.innerHTML = `<source src="${src}" type="${mime}" />`;
        localVideo.load();
        localVideo.play().catch(() => {});
      });
    });
  }

  const frames = Array.from(document.querySelectorAll(".cinema-frame"));
  const sceneTabs = Array.from(document.querySelectorAll("[data-scene-target]"));
  const progressFill = document.getElementById("cinemaProgress");
  const counterEl = document.getElementById("cinemaCounter");
  const toggleBtn = document.getElementById("cinemaToggle");
  const iconPause = document.getElementById("iconPause");
  const iconPlay = document.getElementById("iconPlay");
  const prevBtn = document.getElementById("cinemaPrev");
  const nextBtn = document.getElementById("cinemaNext");

  if (frames.length) {
    const DURATION = 6000;
    let activeIdx = 0;
    let playing = true;
    let elapsed = 0;
    let lastTs = performance.now();

    function showFrame(idx) {
      activeIdx = (idx + frames.length) % frames.length;
      frames.forEach((f, i) => {
        if (i === activeIdx) {
          f.classList.remove("active");
          void f.offsetWidth;
          f.classList.add("active");
        } else {
          f.classList.remove("active");
        }
      });
      sceneTabs.forEach((t, i) => {
        const isCurrent = i === activeIdx;
        t.classList.toggle("active", isCurrent);
        t.setAttribute("aria-selected", String(isCurrent));
      });
      if (counterEl) counterEl.textContent = `${activeIdx + 1} / ${frames.length}`;
      elapsed = 0;
      if (progressFill) progressFill.style.width = "0%";
    }

    function setPlaying(state) {
      playing = state;
      if (cinemaPlayer) cinemaPlayer.classList.toggle("paused", !playing);
      if (iconPause) iconPause.hidden = !playing;
      if (iconPlay) iconPlay.hidden = playing;
      if (toggleBtn) toggleBtn.setAttribute("aria-label", playing ? "Pause slideshow" : "Play slideshow");
    }

    function tick(ts) {
      const dt = Math.min(ts - lastTs, 250);
      lastTs = ts;
      if (playing) {
        elapsed += dt;
        const pct = Math.min((elapsed / DURATION) * 100, 100);
        if (progressFill) progressFill.style.width = `${pct}%`;
        if (elapsed >= DURATION) showFrame(activeIdx + 1);
      }
      requestAnimationFrame(tick);
    }

    if (toggleBtn) toggleBtn.addEventListener("click", () => setPlaying(!playing));
    if (prevBtn) prevBtn.addEventListener("click", () => showFrame(activeIdx - 1));
    if (nextBtn) nextBtn.addEventListener("click", () => showFrame(activeIdx + 1));
    sceneTabs.forEach((tab) => {
      tab.addEventListener("click", () => showFrame(Number(tab.dataset.sceneTarget || 0)));
    });
    requestAnimationFrame(tick);
  }

  /* -----------------------------------------------------------------
     8. FAQ Accordion
     ----------------------------------------------------------------- */
  document.querySelectorAll(".faq-item").forEach((item) => {
    const q = item.querySelector(".faq-question");
    if (!q) return;
    q.addEventListener("click", () => {
      const wasOpen = item.classList.contains("open");
      document.querySelectorAll(".faq-item").forEach((other) => {
        other.classList.remove("open");
        const oq = other.querySelector(".faq-question");
        if (oq) oq.setAttribute("aria-expanded", "false");
      });
      if (!wasOpen) {
        item.classList.add("open");
        q.setAttribute("aria-expanded", "true");
      }
    });
  });

  /* -----------------------------------------------------------------
     9. Service Card "Request Details" Prefill
     ----------------------------------------------------------------- */
  const serviceSelect = document.getElementById("fService");
  const nameInput = document.getElementById("fName");
  document.querySelectorAll(".inquire-trigger").forEach((btn) => {
    btn.addEventListener("click", () => {
      const svc = btn.dataset.service || "";
      if (serviceSelect && svc) serviceSelect.value = svc;
      const contact = document.getElementById("contact");
      if (contact) contact.scrollIntoView({ behavior: "smooth", block: "start" });
      updateDirectWaLink();
      setTimeout(() => nameInput && nameInput.focus(), 550);
    });
  });

  /* -----------------------------------------------------------------
     10. Live WhatsApp Prefill + Python Backend Inquiry Form
     ----------------------------------------------------------------- */
  const form = document.getElementById("inquiryForm");
  const directWaBtn = document.getElementById("directWaBtn");
  const feedback = document.getElementById("formFeedback");
  const submitBtn = document.getElementById("submitBtn");

  function collectFormData() {
    if (!form) return {};
    return {
      name: (form.name?.value || "").trim(),
      phone: (form.phone?.value || "").trim(),
      email: (form.email?.value || "").trim(),
      service: (form.service?.value || "Umrah Packages").trim(),
      travelers: (form.travelers?.value || "").trim(),
      travel_date: (form.travel_date?.value || "").trim(),
      message: (form.message?.value || "").trim(),
    };
  }

  function updateDirectWaLink() {
    if (!directWaBtn) return;
    const d = collectFormData();
    const lines = [
      `Assalamu Alaikum ${brandName},`,
      `I would like to enquire about: *${d.service}*`,
    ];
    if (d.name) lines.push(`Name: ${d.name}`);
    if (d.phone) lines.push(`Phone: ${d.phone}`);
    if (d.travelers) lines.push(`Travelers: ${d.travelers}`);
    if (d.travel_date) lines.push(`Preferred Date: ${d.travel_date}`);
    if (d.message) lines.push(`Details: ${d.message}`);
    directWaBtn.href = `https://wa.me/${waIntl}?text=${encodeURIComponent(lines.join("\n"))}`;
  }

  if (form) {
    form.addEventListener("input", updateDirectWaLink);
    form.addEventListener("change", updateDirectWaLink);

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const payload = collectFormData();

      if (!payload.name || payload.name.length < 2) {
        showFeedback("err", "Please enter your full name.");
        return;
      }
      const digits = payload.phone.replace(/\D/g, "");
      if (digits.length < 8) {
        showFeedback("err", "Please enter a valid phone or WhatsApp number.");
        return;
      }

      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.textContent = "Sending...";
      }

      try {
        const res = await fetch("/api/inquire", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          showFeedback("err", data.error || "Could not submit your enquiry. Please call or WhatsApp us.");
        } else {
          showFeedback("ok", data.message, data.whatsapp_url);
          form.reset();
          updateDirectWaLink();
        }
      } catch (err) {
        showFeedback(
          "err",
          "Could not reach the server. You can send your enquiry directly on WhatsApp.",
          directWaBtn ? directWaBtn.href : ""
        );
      } finally {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.textContent = "Submit Enquiry";
        }
      }
    });
  }

  function showFeedback(type, msg, waHref) {
    if (!feedback) return;
    feedback.hidden = false;
    feedback.className = `form-feedback ${type}`;
    feedback.textContent = msg;
    if (waHref) {
      const br = document.createElement("br");
      const a = document.createElement("a");
      a.href = waHref;
      a.target = "_blank";
      a.rel = "noopener";
      a.textContent = "Continue this enquiry on WhatsApp →";
      feedback.appendChild(br);
      feedback.appendChild(a);
    }
  }
})();
