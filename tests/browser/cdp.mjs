/**
 * Zero-dependency Chrome DevTools Protocol (CDP) helper using Node built-in WebSocket.
 */
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const CHROME_BIN = process.env.CHROME_BIN || "/usr/bin/chromium";

async function waitForJson(url, timeoutMs = 15000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const res = await fetch(url);
      if (res.ok) return await res.json();
    } catch {}
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error(`Timed out waiting for Chromium CDP endpoint at ${url}`);
}

export async function launchChromium({ port = 0, width = 1440, height = 900, enableWebGL = false } = {}) {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "medved-cdp-"));
  const chosenPort = port || 9222 + Math.floor(Math.random() * 500);
  const glFlags = enableWebGL
    ? ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"]
    : ["--disable-gpu"];
  const proc = spawn(
    CHROME_BIN,
    [
      "--headless=new",
      ...glFlags,
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--disable-background-networking",
      `--user-data-dir=${tmpDir}`,
      `--window-size=${width},${height}`,
      `--remote-debugging-port=${chosenPort}`,
      "about:blank",
    ],
    { stdio: ["ignore", "pipe", "pipe"] },
  );

  try {
    const targets = await waitForJson(`http://127.0.0.1:${chosenPort}/json/list`);
    const pageTarget = targets.find((t) => t.type === "page") || targets[0];
    if (!pageTarget?.webSocketDebuggerUrl) {
      throw new Error("No page target exposed by Chromium CDP.");
    }
    const ws = new WebSocket(pageTarget.webSocketDebuggerUrl);
    await new Promise((resolve, reject) => {
      ws.addEventListener("open", resolve, { once: true });
      ws.addEventListener("error", reject, { once: true });
    });

    let nextId = 1;
    const pending = new Map();
    const eventHandlers = new Map();

    ws.addEventListener("message", (ev) => {
      const msg = JSON.parse(String(ev.data));
      if (msg.id && pending.has(msg.id)) {
        const { resolve, reject } = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message || JSON.stringify(msg.error)));
        else resolve(msg.result);
      } else if (msg.method && eventHandlers.has(msg.method)) {
        for (const fn of eventHandlers.get(msg.method)) fn(msg.params);
      }
    });

    const send = (method, params = {}) =>
      new Promise((resolve, reject) => {
        const id = nextId++;
        pending.set(id, { resolve, reject });
        ws.send(JSON.stringify({ id, method, params }));
      });

    const on = (method, fn) => {
      if (!eventHandlers.has(method)) eventHandlers.set(method, []);
      eventHandlers.get(method).push(fn);
    };

    await send("Page.enable");
    await send("Runtime.enable");
    await send("Network.enable");
    await send("Log.enable");

    const consoleErrors = [];
    const requests = [];
    on("Runtime.exceptionThrown", (p) => {
      consoleErrors.push(p.exceptionDetails?.text || "Runtime exception");
    });
    on("Runtime.consoleAPICalled", (p) => {
      if (p.type === "error") {
        consoleErrors.push((p.args || []).map((a) => a.value ?? a.description ?? "").join(" "));
      }
    });
    on("Network.requestWillBeSent", (p) => {
      requests.push(p.request?.url || "");
    });

    async function evalJs(expression) {
      const res = await send("Runtime.evaluate", {
        expression,
        awaitPromise: true,
        returnByValue: true,
      });
      if (res.exceptionDetails) {
        throw new Error(`JS error: ${res.exceptionDetails.text}`);
      }
      return res.result?.value;
    }

    async function goto(url, waitMs = 400) {
      const loadPromise = new Promise((resolve) => {
        const handler = () => resolve();
        on("Page.loadEventFired", handler);
        setTimeout(resolve, 10000);
      });
      await send("Page.navigate", { url });
      await loadPromise;
      if (waitMs > 0) await new Promise((r) => setTimeout(r, waitMs));
    }

    async function setViewport(w, h) {
      await send("Emulation.setDeviceMetricsOverride", {
        width: w,
        height: h,
        deviceScaleFactor: 1,
        mobile: w <= 500,
      });
      await new Promise((r) => setTimeout(r, 150));
    }

    async function screenshot(filePath) {
      const { data } = await send("Page.captureScreenshot", { format: "png" });
      fs.writeFileSync(filePath, Buffer.from(data, "base64"));
    }

    async function screenshotSelector(selector, filePath) {
      const box = await evalJs(`(() => {
        const el = document.querySelector(${JSON.stringify(selector)});
        if (!el) return null;
        el.scrollIntoView({ behavior: "instant", block: "start" });
        const r = el.getBoundingClientRect();
        return {
          x: Math.max(0, r.left + window.scrollX),
          y: Math.max(0, r.top + window.scrollY),
          width: Math.max(1, r.width),
          height: Math.max(1, r.height),
        };
      })()`);
      if (!box) throw new Error(`Selector not found for screenshot: ${selector}`);
      await new Promise((r) => setTimeout(r, 200));
      const { data } = await send("Page.captureScreenshot", {
        format: "png",
        captureBeyondViewport: true,
        clip: { x: box.x, y: box.y, width: box.width, height: box.height, scale: 1 },
      });
      fs.writeFileSync(filePath, Buffer.from(data, "base64"));
    }

    async function close() {
      try {
        ws.close();
      } catch {}
      proc.kill("SIGTERM");
      await new Promise((r) => setTimeout(r, 200));
      fs.rmSync(tmpDir, { recursive: true, force: true });
    }

    return { send, on, evalJs, goto, setViewport, screenshot, screenshotSelector, consoleErrors, requests, close };
  } catch (err) {
    proc.kill("SIGTERM");
    fs.rmSync(tmpDir, { recursive: true, force: true });
    throw err;
  }
}
