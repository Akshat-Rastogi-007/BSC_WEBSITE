/* ============================================================
   BSC — Bennett Springer Club
   Interactions, Animations & Event Slideshow
   ============================================================ */

document.addEventListener("DOMContentLoaded", () => {

  // ---------- Scroll-triggered reveal animations ----------
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { root: null, rootMargin: "0px", threshold: 0.1 }
  );

  document.querySelectorAll(".reveal").forEach((el) => {
    revealObserver.observe(el);
  });

  // ---------- Sticky header scroll behavior ----------
  const header = document.getElementById("site-header");
  let lastScrollY = window.scrollY;

  window.addEventListener("scroll", () => {
    const currentScrollY = window.scrollY;
    
    // Add scrolled class for background styling
    if (currentScrollY > 80) {
      header.classList.add("scrolled");
    } else {
      header.classList.remove("scrolled");
    }

    // Hide header on scroll down, show on scroll up
    if (currentScrollY > 150 && currentScrollY > lastScrollY) {
      header.classList.add("header-hidden");
    } else {
      header.classList.remove("header-hidden");
    }
    
    lastScrollY = currentScrollY;
  }, { passive: true });

  // ---------- Mobile navigation toggle ----------
  const hamburger = document.getElementById("hamburger");
  const mobileNav = document.getElementById("mobile-nav");

  if (hamburger && mobileNav) {
    hamburger.addEventListener("click", () => {
      hamburger.classList.toggle("open");
      mobileNav.classList.toggle("open");
      document.body.style.overflow = mobileNav.classList.contains("open") ? "hidden" : "";
    });

    // Close mobile nav when a link is clicked
    mobileNav.querySelectorAll(".nav-link, .btn-inquire").forEach((link) => {
      link.addEventListener("click", () => {
        hamburger.classList.remove("open");
        mobileNav.classList.remove("open");
        document.body.style.overflow = "";
      });
    });
  }

  // ---------- Smooth scroll for anchor links ----------
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", (e) => {
      const targetId = anchor.getAttribute("href");
      if (targetId === "#") return;

      const target = document.querySelector(targetId);
      if (target) {
        e.preventDefault();
        const headerHeight = header ? header.offsetHeight : 0;
        const targetPosition = target.getBoundingClientRect().top + window.scrollY - headerHeight - 24;

        window.scrollTo({
          top: targetPosition,
          behavior: "smooth",
        });
      }
    });
  });

  // ---------- Inquire button scroll to contact ----------
  document.querySelectorAll(".btn-inquire").forEach((btn) => {
    btn.addEventListener("click", () => {
      const contact = document.getElementById("contact");
      if (contact) {
        const headerHeight = header ? header.offsetHeight : 0;
        const targetPosition = contact.getBoundingClientRect().top + window.scrollY - headerHeight - 24;
        window.scrollTo({ top: targetPosition, behavior: "smooth" });
      }
    });
  });

  // ---------- Hide initials when photo loads ----------
  document.querySelectorAll(".member-photo img").forEach((img) => {
    if (img.complete && img.naturalWidth > 0) {
      const initials = img.parentElement.querySelector(".member-initials");
      if (initials) initials.style.display = "none";
    } else {
      img.addEventListener("load", () => {
        const initials = img.parentElement.querySelector(".member-initials");
        if (initials) initials.style.display = "none";
      });
      img.addEventListener("error", () => {
        img.style.display = "none";
      });
    }
  });

  // ---------- Event Image Slideshow / Lightbox ----------
  //
  // Event images are expected in: images/events/<event-folder-name>/
  // Each event card has a data-event attribute matching the subfolder name.
  // The slideshow will scan for images in that folder.
  //
  // Since we can't do server-side directory listing from a static HTML file,
  // we define the event gallery data here. When you add new events,
  // just add a new entry to this object with the image filenames.
  //
  // Format:
  //   "folder_name": {
  //     title: "Event Title",
  //     images: ["img1.jpg", "img2.jpg", ...]
  //   }

          const eventGalleries = {
    "Choose Right, Start Right event": {
      title: "Choose Right, Start Right",
      images: ["16.png", "1775113186225.jpg", "1775113186401.jpg", "1775113186428.jpg"]
    },
  };

  // Lightbox elements
  const lightbox = document.getElementById("lightbox");
  const lightboxImg = document.getElementById("lightbox-img");
  const lightboxTitle = document.getElementById("lightbox-title");
  const lightboxCounter = document.getElementById("lightbox-counter");
  const lightboxClose = document.getElementById("lightbox-close");
  const lightboxPrev = document.getElementById("lightbox-prev");
  const lightboxNext = document.getElementById("lightbox-next");

  let currentGallery = [];
  let currentIndex = 0;
  let currentEventFolder = "";

  function openLightbox(eventKey) {
    const gallery = eventGalleries[eventKey];
    if (!gallery || gallery.images.length === 0) return;

    currentEventFolder = eventKey;
    currentGallery = gallery.images;
    currentIndex = 0;

    lightboxTitle.textContent = gallery.title;
    showSlide(0);

    lightbox.classList.add("open");
    document.body.style.overflow = "hidden";
  }

  function closeLightbox() {
    lightbox.classList.remove("open");
    document.body.style.overflow = "";
  }

  function showSlide(index) {
    if (index < 0) index = currentGallery.length - 1;
    if (index >= currentGallery.length) index = 0;
    currentIndex = index;

    const imgPath = `events/${currentEventFolder}/${currentGallery[currentIndex]}`;
    lightboxImg.style.opacity = "0";

    setTimeout(() => {
      lightboxImg.src = imgPath;
      lightboxImg.alt = `${lightboxTitle.textContent} — Photo ${currentIndex + 1}`;
      lightboxImg.style.opacity = "1";
    }, 150);

    lightboxCounter.textContent = `${currentIndex + 1} / ${currentGallery.length}`;

    // Hide nav arrows if only 1 image
    const showNav = currentGallery.length > 1;
    lightboxPrev.style.display = showNav ? "flex" : "none";
    lightboxNext.style.display = showNav ? "flex" : "none";
  }

  // Event card click handlers
  document.querySelectorAll(".event-card[data-event]").forEach((card) => {
    card.addEventListener("click", (e) => {
      // Don't trigger if clicking a link inside the card
      if (e.target.closest("a")) return;

      const eventKey = card.dataset.event;
      openLightbox(eventKey);
    });
  });

  // Lightbox controls
  if (lightboxClose) {
    lightboxClose.addEventListener("click", closeLightbox);
  }

  if (lightboxPrev) {
    lightboxPrev.addEventListener("click", () => showSlide(currentIndex - 1));
  }

  if (lightboxNext) {
    lightboxNext.addEventListener("click", () => showSlide(currentIndex + 1));
  }

  // Close on overlay click (outside image)
  if (lightbox) {
    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox || e.target.classList.contains("lightbox-content")) {
        closeLightbox();
      }
    });
  }

  // Keyboard navigation
  document.addEventListener("keydown", (e) => {
    if (!lightbox.classList.contains("open")) return;

    switch (e.key) {
      case "Escape":
        closeLightbox();
        break;
      case "ArrowLeft":
        showSlide(currentIndex - 1);
        break;
      case "ArrowRight":
        showSlide(currentIndex + 1);
        break;
    }
  });

  // ---------- Fallback: if event folder doesn't exist, use card image ----------
  // When the lightbox image fails to load (folder doesn't exist yet),
  // fall back to the event card's own image
  if (lightboxImg) {
    lightboxImg.addEventListener("error", () => {
      // Try to load from the flat events folder instead
      const fallbackPath = `events/${currentGallery[currentIndex]}`;
      if (lightboxImg.src.indexOf(fallbackPath) === -1) {
        lightboxImg.src = fallbackPath;
      }
    });
  }

});
