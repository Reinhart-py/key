/* Workbox Service Worker Blueprint (NetworkFirst for API, StaleWhileRevalidate for assets) */
importScripts("https://storage.googleapis.com/workbox-cdn/releases/7.1.0/workbox-sw.js");

if (self.workbox) {
  const { registerRoute } = self.workbox.routing;
  const { NetworkFirst, StaleWhileRevalidate, CacheFirst } = self.workbox.strategies;
  const { ExpirationPlugin } = self.workbox.expiration;

  // API requests: prefer fresh network response, fallback to cache if offline
  registerRoute(
    ({ url }) => url.pathname.startsWith("/api/"),
    new NetworkFirst({
      cacheName: "api-cache",
      networkTimeoutSeconds: 5,
      plugins: [new ExpirationPlugin({ maxEntries: 50, maxAgeSeconds: 300 })],
    })
  );

  // Static JS/CSS: serve fast from cache while updating in background
  registerRoute(
    ({ request }) => request.destination === "script" || request.destination === "style",
    new StaleWhileRevalidate({ cacheName: "static-assets" })
  );

  // Images: cache first with 30-day expiration
  registerRoute(
    ({ request }) => request.destination === "image",
    new CacheFirst({
      cacheName: "image-cache",
      plugins: [new ExpirationPlugin({ maxEntries: 100, maxAgeSeconds: 30 * 24 * 60 * 60 })],
    })
  );
}
