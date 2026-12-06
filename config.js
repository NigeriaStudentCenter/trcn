// Site configuration. The demo build overwrites this file.
window.TRCN_CONFIG = {
  site: "full",                      // "full" (trcncpd.com) or "demo" (trcn.bsoedu.org)
  dataUrl: "content/modules.json",   // demo uses content/demo.json
  leadershipUrl: "content/leadership.json", // demo uses content/leadership-demo.json
  skeUrl: "content/ske.json",        // demo uses content/ske-demo.json
  fullCourseUrl: "https://trcncpd.com",
  demoUrl: "https://trcn.bsoedu.org",
  // Learner accounts, certificates and TRCN credits use the same Worker. Set lms: false to switch them off.
  lms: true,
  // Online Tutor endpoint (Cloudflare Worker). Leave empty to run the tutor in offline demo mode.
  aiEndpoint: "https://trcn-ai-tutor.john-180.workers.dev"
};
