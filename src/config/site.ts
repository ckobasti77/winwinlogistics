/**
 * Centralized company configuration for Win Win Logistics.
 *
 * BEFORE SUBMITTING TO RINGCENTRAL / A2P 10DLC:
 * Update `legalName`, `address`, `email`, and `mainPhone` below with the
 * official business details provided by the company owner.
 * EIN belongs only to the RingCentral registration — never publish it on the site.
 */
export const siteConfig = {
  companyName: 'Win Win Logistics',
  legalName: 'Win Win Logistics LLC',
  tagline: 'Interstate Freight & Dedicated Carrier Operations',

  // Recruitment line confirmed in client brief
  recruitmentPhone: '(835) 201-0931',
  recruitmentPhoneHref: 'tel:+18352010931',

  // Replace with official company details from the owner before TCR submission
  mainPhone: '(835) 201-0931',
  mainPhoneHref: 'tel:+18352010931',
  email: 'recruiting@winwinlogistics.com',
  emailHref: 'mailto:recruiting@winwinlogistics.com',
  // Official registered address per FMCSA SAFER (USDOT 8999094)
  address: '1240 Win Dr Unit 105, Bethlehem, PA 18017-7061',

  dispatchHours: 'Monday – Saturday, 7:00 AM – 7:00 PM ET',

  /**
   * Optional static form submission endpoint (e.g. Formspree or Web3Forms).
   * Leave empty to handle submissions client-side with full validation and
   * local SMS opt-in audit logging; paste an endpoint URL to forward live
   * applications + SMS consent timestamps directly to the client's inbox.
   */
  formEndpoint: '',

  navLinks: [
    { label: 'Home', href: '/#home' },
    { label: 'About Us', href: '/#about' },
    { label: 'Services', href: '/#services' },
    { label: 'Careers', href: '/#careers' },
    { label: 'Contact', href: '/#contact' },
  ],

  legalLinks: [
    { label: 'Privacy Policy', href: '/privacy-policy' },
    { label: 'SMS Terms & Conditions', href: '/sms-terms' },
  ],
} as const;
