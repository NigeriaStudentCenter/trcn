// Site configuration. The demo build overwrites this file.
window.TRCN_CONFIG = {
  site: "full",                      // "full" (teachercpd.bsoedu.org) or "demo" (trcn.bsoedu.org)
  dataUrl: "content/modules.json",   // demo uses content/demo.json
  leadershipUrl: "content/leadership.json", // demo uses content/leadership-demo.json
  skeUrl: "content/ske.json",        // demo uses content/ske-demo.json
  fullCourseUrl: "https://teachercpd.bsoedu.org",
  demoUrl: "https://trcn.bsoedu.org",
  // Learner accounts, certificates and TRCN credits use the same Worker. Set lms: false to switch them off.
  lms: true,
  // Online Tutor endpoint (Cloudflare Worker). Leave empty to run the tutor in offline demo mode.
  aiEndpoint: "https://teachercpd-relay-bsoedu.azurewebsites.net",
  // Natural voices for the simulations in Hausa, Yoruba and Igbo (English always uses Ezinne).
  // Options: spitch-amina, spitch-zainab (ha) · spitch-sade, spitch-funmi (yo) · spitch-ngozi, spitch-amara (ig)
  //          awarri-ha, awarri-yo, awarri-ig. Change after the language experts have compared the samples (voices.html).
  naturalVoices: { ha: "spitch-amina", yo: "spitch-sade", ig: "spitch-ngozi" }
};
