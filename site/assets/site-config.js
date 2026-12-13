/* ============================================================
   SITE SETTINGS – the only file you need to edit after upload.
   Fill the values between quotes, save, and re-upload this file.
   ============================================================ */
window.SITE_CONFIG = {
  ga4: "",               // Google Analytics 4 ID, e.g. "G-XXXXXXX"
  gtm: "",               // Google Tag Manager ID (optional), e.g. "GTM-XXXXXX"
  adsense: "",           // AdSense publisher ID, e.g. "ca-pub-XXXXXXXXXXXX"
  clarity: "",           // Microsoft Clarity ID (optional)
  contactFormKey: "",    // Web3Forms access key (free at web3forms.com) — or fill formEndpoint
  formEndpoint: "",      // Formspree endpoint, used instead of Web3Forms if filled
  contactEmail: "info@example.com", // shown on Contact page and used if no form key is set
  consentRequired: true, // show the cookie banner
  consentVersion: 1,     // raise this number to ask every visitor for consent again
  consentText: {},       // optional: { title, text, accept, reject, customise, save }
  showDoNotSell: false,  // true = show the "Do Not Sell or Share" footer link (California)
  customHead: [],        // extra <head> snippets (strings)
  customBody: []         // extra end-of-body snippets (strings)
};
