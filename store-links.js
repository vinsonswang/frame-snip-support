// Attribute identifiable ChatGPT visits without cookies, storage, or analytics requests.
(() => {
  const page = new URL(window.location.href);
  const referrer = document.referrer ? new URL(document.referrer).hostname : "";
  const source = page.searchParams.get("utm_source")?.toLowerCase();
  if (source !== "chatgpt.com" && !["chatgpt.com", "www.chatgpt.com", "chat.openai.com"].includes(referrer)) return;

  for (const link of document.querySelectorAll("a[href]")) {
    const target = new URL(link.href);
    if (target.hostname === "apps.apple.com" && target.searchParams.has("ct")) {
      target.searchParams.set("ct", "chatgpt_web");
    } else if (target.origin === page.origin &&
               /^\/frame-snip-support\/(?:en\/|guides\/[^/]+\/(?:en|zh)\/)?(?:index\.html)?$/.test(target.pathname)) {
      target.searchParams.set("utm_source", "chatgpt.com");
    } else {
      continue;
    }
    link.href = target.href;
  }
})();
