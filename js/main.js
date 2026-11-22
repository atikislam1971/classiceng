/**
 * Classic Engineering Ltd (celbn.com) - Master JavaScript
 * Features: Adaptive Navbar, Hero Slider with Segmented Progress,
 * Counter Animations, Project Filters, Circular Scroll Progress Meter.
 */

document.addEventListener('DOMContentLoaded', () => {
  'use strict';

  // 1. Adaptive Header Scroll
  const headerWrapper = document.querySelector('.rv-header-wrapper');
  const handleScroll = () => {
    if (window.scrollY > 45) {
      headerWrapper?.classList.add('is-scrolled');
    } else {
      headerWrapper?.classList.remove('is-scrolled');
    }
  };
  window.addEventListener('scroll', handleScroll, { passive: true });
  handleScroll();

  // 2. Swiper Hero Carousel Setup
  const heroSliderEl = document.querySelector('.rv-hero-slider');
  let heroSwiper = null;

  if (heroSliderEl && typeof Swiper !== 'undefined') {
    const tabs = document.querySelectorAll('.rv-slider-tab');
    const counterCurrent = document.querySelector('.rv-counter-current');

    heroSwiper = new Swiper('.rv-hero-slider', {
      loop: true,
      effect: 'fade',
      fadeEffect: {
        crossFade: true
      },
      speed: 800,
      autoplay: {
        delay: 6000,
        disableOnInteraction: false
      },
      on: {
        slideChange: function () {
          const realIndex = this.realIndex;
          
          // Update Segmented Tab states
          tabs.forEach((tab, idx) => {
            if (idx === realIndex) {
              tab.classList.add('active');
            } else {
              tab.classList.remove('active');
            }
          });

          // Update Counter 01 / 05
          if (counterCurrent) {
            counterCurrent.textContent = `0${realIndex + 1}`;
          }
        }
      }
    });

    // Segmented tab click events
    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => {
        heroSwiper.slideToLoop(index);
      });
    });

    // Custom Arrow Controls
    const prevBtn = document.querySelector('.rv-slider-prev');
    const nextBtn = document.querySelector('.rv-slider-next');

    if (prevBtn) {
      prevBtn.addEventListener('click', () => heroSwiper.slidePrev());
    }
    if (nextBtn) {
      nextBtn.addEventListener('click', () => heroSwiper.slideNext());
    }

    // Play / Pause Toggle
    const pauseBtn = document.querySelector('.rv-slider-pause');
    let isPlaying = true;
    if (pauseBtn) {
      pauseBtn.addEventListener('click', () => {
        if (isPlaying) {
          heroSwiper.autoplay.stop();
          pauseBtn.innerHTML = '<i class="fa-solid fa-play"></i>';
          isPlaying = false;
        } else {
          heroSwiper.autoplay.start();
          pauseBtn.innerHTML = '<i class="fa-solid fa-pause"></i>';
          isPlaying = true;
        }
      });
    }
  }

  // 3. Projects Showcase Slider (If present on homepage)
  const projectSliderEl = document.querySelector('.rv-projects-slider');
  if (projectSliderEl && typeof Swiper !== 'undefined') {
    new Swiper('.rv-projects-slider', {
      slidesPerView: 1,
      spaceBetween: 24,
      loop: true,
      autoplay: {
        delay: 5000,
        pauseOnMouseEnter: true
      },
      navigation: {
        nextEl: '.rv-proj-next',
        prevEl: '.rv-proj-prev'
      },
      breakpoints: {
        640: {
          slidesPerView: 2,
          spaceBetween: 20
        },
        1024: {
          slidesPerView: 3,
          spaceBetween: 28
        }
      }
    });
  }

  // 4. Number Counters with IntersectionObserver
  const counterItems = document.querySelectorAll('.rv-counter-target');
  if (counterItems.length > 0) {
    const animateCounter = (el) => {
      const target = parseInt(el.getAttribute('data-target') || '0', 10);
      const duration = 1800; // 1.8 seconds
      const stepTime = 20;
      const steps = duration / stepTime;
      const increment = target / steps;
      let current = 0;

      const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
          el.textContent = target.toLocaleString();
          clearInterval(timer);
        } else {
          el.textContent = Math.floor(current).toLocaleString();
        }
      }, stepTime);
    };

    const counterObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          animateCounter(entry.target);
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.3 });

    counterItems.forEach(item => counterObserver.observe(item));
  }

  // 5. Project Category Filtering (For Gallery & Projects Page)
  const filterBtns = document.querySelectorAll('.rv-filter-btn');
  const projectCards = document.querySelectorAll('.rv-project-item');

  if (filterBtns.length > 0 && projectCards.length > 0) {
    filterBtns.forEach(btn => {
      btn.addEventListener('click', function () {
        filterBtns.forEach(b => b.classList.remove('active'));
        this.classList.add('active');

        const filterValue = this.getAttribute('data-filter');

        projectCards.forEach(card => {
          const category = card.getAttribute('data-category');
          if (filterValue === 'all' || category === filterValue || category?.includes(filterValue)) {
            card.style.display = 'block';
            setTimeout(() => {
              card.style.opacity = '1';
              card.style.transform = 'scale(1)';
            }, 50);
          } else {
            card.style.opacity = '0';
            card.style.transform = 'scale(0.95)';
            setTimeout(() => {
              card.style.display = 'none';
            }, 300);
          }
        });
      });
    });
  }

  // 6. Scroll-To-Top Circular Progress Meter
  const progressWrap = document.querySelector('.rv-progress-wrap');
  const progressPath = document.querySelector('.rv-progress-wrap path');

  if (progressWrap && progressPath) {
    const pathLength = progressPath.getTotalLength();
    progressPath.style.transition = progressPath.style.WebkitTransition = 'none';
    progressPath.style.strokeDasharray = `${pathLength} ${pathLength}`;
    progressPath.style.strokeDashoffset = pathLength;
    progressPath.getBoundingClientRect();
    progressPath.style.transition = progressPath.style.WebkitTransition = 'stroke-dashoffset 10ms linear';

    const updateProgress = () => {
      const scroll = window.scrollY;
      const height = document.documentElement.scrollHeight - window.innerHeight;
      const progress = pathLength - (scroll * pathLength / height);
      progressPath.style.strokeDashoffset = progress;

      if (scroll > 150) {
        progressWrap.classList.add('active-progress');
      } else {
        progressWrap.classList.remove('active-progress');
      }
    };

    updateProgress();
    window.addEventListener('scroll', updateProgress, { passive: true });

    progressWrap.addEventListener('click', (event) => {
      event.preventDefault();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // 7. Contact Form Submission (Demo handling)
  const contactForm = document.getElementById('rvContactForm');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      const feedback = document.getElementById('rvFormFeedback');
      const submitBtn = contactForm.querySelector('button[type="submit"]');

      if (submitBtn) {
        const originalText = submitBtn.innerHTML;
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i> Sending Inquiry...';

        setTimeout(() => {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalText;
          contactForm.reset();

          if (feedback) {
            feedback.innerHTML = `
              <div class="alert alert-success alert-dismissible fade show" role="alert">
                <i class="fa-solid fa-circle-check me-2"></i>
                <strong>Thank you!</strong> Your message has been received. Our engineering support team will contact you shortly.
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
              </div>
            `;
          }
        }, 1200);
      }
    });
  }
});
