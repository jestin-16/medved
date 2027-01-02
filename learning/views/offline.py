"""PWA manifest, account-scoped service worker, offline sync API, and health endpoint."""

import json

from django.db import connection
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from ..services.offline import MAX_SYNC_BATCH_SIZE, process_offline_sync_batch


def pwa_manifest(request):
    manifest = {
        "name": "MEDVED Medical Education",
        "short_name": "MEDVED",
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#fffcf8",
        "theme_color": "#ffad65",
        "icons": [
            {
                "src": "/static/learning/mark.svg",
                "sizes": "any",
                "type": "image/svg+xml",
            }
        ],
    }
    return JsonResponse(manifest, content_type="application/manifest+json")


def service_worker(request):
    js = """
const SHELL_CACHE = 'medved-shell-v3';
const OFFLINE_CACHE_PREFIX = 'medved-offline-lessons-v2:';
const SHELL_ASSETS = [
  '/static/learning/site.css',
  '/static/learning/platform.css',
  '/static/learning/mark.svg',
  '/static/learning/offline.js',
  '/offline/'
];
const PRIVATE_PREFIXES = ['/dashboard/', '/results/', '/reports/', '/account/', '/admin/', '/assistant/', '/api/', '/login/', '/signup/', '/password-reset/', '/reset/', '/questions/', '/practice/sets/', '/stations/'];

let activeScope = 'guest';

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE).then((cache) => cache.addAll(SHELL_ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys
          .filter((k) => (k.startsWith('medved-shell-') && k !== SHELL_CACHE) || k === 'medved-offline-lessons-v1')
          .map((k) => caches.delete(k))
      ))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('message', (event) => {
  const data = event.data || {};
  if (data.type === 'SET_SCOPE' && typeof data.scope === 'string') {
    activeScope = data.scope || 'guest';
  }
  if (data.type === 'CLEAR_PRIVATE_CACHE') {
    const scopeToDelete = typeof data.scope === 'string' && data.scope.startsWith('user:')
      ? data.scope
      : activeScope;
    activeScope = 'guest';
    if (scopeToDelete && scopeToDelete.startsWith('user:')) {
      event.waitUntil(caches.delete(OFFLINE_CACHE_PREFIX + scopeToDelete));
    }
  }
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  if (PRIVATE_PREFIXES.some((prefix) => url.pathname.startsWith(prefix))) {
    return;
  }

  if (url.pathname.startsWith('/static/')) {
    const isCodeAsset = url.pathname.endsWith('.css') || url.pathname.endsWith('.js');
    const isBrandIcon = url.pathname === '/static/learning/mark.svg';
    if (isBrandIcon || (isCodeAsset && !url.pathname.startsWith('/static/learning/viewer.shared-'))) {
      event.respondWith(
        // Revalidate stable entry URLs before using the offline copy.
        fetch(req, { cache: 'no-cache' })
          .then((res) => {
            if (res.ok) {
              const copy = res.clone();
              caches.open(SHELL_CACHE).then((c) => c.put(req, copy));
            }
            return res;
          })
          .catch(() => caches.match(req))
      );
      return;
    }
    event.respondWith(
      caches.match(req).then((cached) => cached || fetch(req).then((res) => {
        if (res.ok) {
          const copy = res.clone();
          caches.open(SHELL_CACHE).then((c) => c.put(req, copy));
        }
        return res;
      }))
    );
    return;
  }

  if (req.mode === 'navigate') {
    event.respondWith(
      fetch(req).catch(async () => {
        const scopedCacheName = OFFLINE_CACHE_PREFIX + (activeScope || 'guest');
        const scopedCache = await caches.open(scopedCacheName);
        const directMatch = await scopedCache.match(req.url);
        if (directMatch) return directMatch;

        // Map /lessons/<id>/ navigations to cached /lessons/<id>/offline-content/ within active scope only
        const lessonMatch = url.pathname.match(/^\\/lessons\\/(\\d+)\\/$/);
        if (lessonMatch) {
          const offlineContentUrl = `${url.origin}/lessons/${lessonMatch[1]}/offline-content/`;
          const contentMatch = await scopedCache.match(offlineContentUrl);
          if (contentMatch) return contentMatch;
        }
        return caches.match('/offline/');
      })
    );
  }
});
""".strip()
    resp = HttpResponse(js, content_type="application/javascript")
    resp["Service-Worker-Allowed"] = "/"
    resp["Cache-Control"] = "no-cache"
    return resp


def offline_view(request):
    return render(request, "learning/offline.html")


@require_POST
def api_offline_sync(request):
    # Return JSON 401 instead of redirecting to HTML /login/ so client queues are never discarded
    if not request.user.is_authenticated:
        return JsonResponse(
            {
                "error": "Session expired. Please sign in to synchronize pending progress.",
                "code": "auth_required",
            },
            status=401,
        )

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON payload."}, status=400)

    items = payload.get("items")
    if not isinstance(items, list):
        return JsonResponse({"error": "Expected items list."}, status=400)

    if len(items) > MAX_SYNC_BATCH_SIZE:
        result = process_offline_sync_batch(request.user, items[:MAX_SYNC_BATCH_SIZE])
        result["remaining_in_request"] = len(items) - MAX_SYNC_BATCH_SIZE
        return JsonResponse(result)

    return JsonResponse(process_offline_sync_batch(request.user, items))


@require_GET
def health_check(request):
    """Lightweight application and database readiness check."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        return JsonResponse({"status": "ok", "database": "ok"})
    except Exception:
        return JsonResponse({"status": "error", "database": "unavailable"}, status=503)
