import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';

gsap.registerPlugin(ScrollTrigger);

export function initSiteAnimations() {
  const mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', () => {
    // 1. Hero entrance choreography — smooth exponential ease-out on initial paint
    const heroTl = gsap.timeline({
      defaults: { ease: 'expo.out', duration: 0.95 },
    });

    const heroMedia = document.querySelector<HTMLElement>('[data-hero-media]');
    const heroItems = document.querySelectorAll<HTMLElement>('[data-hero-enter]');

    if (heroMedia) {
      heroTl.from(
        heroMedia,
        {
          scale: 1.06,
          duration: 1.4,
          ease: 'power2.out',
          clearProps: 'transform',
        },
        0
      );
    }

    if (heroItems.length > 0) {
      heroTl.from(
        heroItems,
        {
          y: 24,
          opacity: 0,
          stagger: 0.09,
          clearProps: 'transform,opacity',
        },
        0.12
      );
    }

    // 2. Photographic scroll-driven framing reveal + gentle highway parallax
    document.querySelectorAll<HTMLElement>('[data-photo-reveal]').forEach((frame) => {
      gsap.from(frame, {
        clipPath: 'inset(8% 0% 8% 0%)',
        duration: 1.0,
        ease: 'expo.out',
        clearProps: 'clipPath',
        scrollTrigger: {
          trigger: frame,
          start: 'top 84%',
          once: true,
        },
      });

      const img = frame.querySelector('img');
      if (img) {
        gsap.fromTo(
          img,
          { yPercent: -3 },
          {
            yPercent: 3,
            ease: 'none',
            scrollTrigger: {
              trigger: frame,
              start: 'top bottom',
              end: 'bottom top',
              scrub: 0.6,
            },
          }
        );
      }
    });

    // 3. Staggered editorial ledger rows (Transportation Services)
    const serviceRows = gsap.utils.toArray<HTMLElement>('[data-service-row]');
    if (serviceRows.length > 0) {
      ScrollTrigger.batch(serviceRows, {
        start: 'top 88%',
        once: true,
        onEnter: (batch) => {
          gsap.from(batch, {
            y: 22,
            opacity: 0,
            duration: 0.7,
            stagger: 0.08,
            ease: 'power3.out',
            clearProps: 'transform,opacity',
          });
        },
      });
    }

    // 4. Clean section reveals for text blocks & contact items
    document.querySelectorAll<HTMLElement>('[data-reveal]').forEach((el) => {
      gsap.from(el, {
        y: 20,
        opacity: 0,
        duration: 0.75,
        ease: 'power3.out',
        clearProps: 'transform,opacity',
        scrollTrigger: {
          trigger: el,
          start: 'top 86%',
          once: true,
        },
      });
    });
  });
}
