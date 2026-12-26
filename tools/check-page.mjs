#!/usr/bin/env node
// Opens the page in a real (headless) Chrome, presses "Esegui" on every step of
// every lesson and compares what the page prints with what the terminal prints
// for the same command. Then tries a wrong value and a stopped run.
// No dependencies: Chrome is driven through the DevTools Protocol.
//
// Usage: node tools/check-page.mjs            (starts its own local server)
//        node tools/check-page.mjs --only it|en|rest   (one part: the steps of the lessons in one language,
//                                                  or everything else; the parts can run at the same time)
//        node tools/check-page.mjs --shots DIR   (also saves screenshots there)

import { spawn, execFileSync } from "node:child_process";
import { mkdtempSync, rmSync, mkdirSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const onlyAt = process.argv.indexOf("--only");
const ONLY = onlyAt > 0 ? process.argv[onlyAt + 1] : null;
const WEB_PORT = 8123 + ["it", "en", "rest"].indexOf(ONLY) + 1;
const CHROME_PORT = 9478 + ["it", "en", "rest"].indexOf(ONLY) + 1;
const BASE = `http://127.0.0.1:${WEB_PORT}/`;
const shotsAt = process.argv.indexOf("--shots");
const SHOTS = shotsAt > 0 ? process.argv[shotsAt + 1] : null;

const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
const profile = mkdtempSync(join(tmpdir(), "mfm-chrome-"));
const server = spawn("python3", ["tools/serve.py", String(WEB_PORT)], { cwd: ROOT, stdio: "ignore" });
const chrome = spawn(process.env.CHROME || "google-chrome", [
    "--headless=new", "--disable-gpu", "--no-sandbox",
    `--user-data-dir=${profile}`, `--remote-debugging-port=${CHROME_PORT}`,
    "--disable-background-timer-throttling", "--disable-backgrounding-occluded-windows",
    "--disable-renderer-backgrounding", "--window-size=1100,900", "about:blank",
], { stdio: "ignore" });
for (const signal of ["SIGTERM", "SIGINT"]) process.on(signal, () => process.exit(1));   // stopped halfway: still tidy up
process.on("exit", () => {
    try { chrome.kill(); } catch {}
    try { server.kill(); } catch {}
    try { rmSync(profile, { recursive: true, force: true }); } catch {}
});

let failures = 0;
const check = (ok, what) => { console.log(`${ok ? "ok    " : "FAILED"}  ${what}`); if (!ok) failures++; };

function finish() {
    check(pageErrors.length === 0, `no JavaScript errors in the page${pageErrors.length ? ": " + pageErrors.join(" | ") : ""}`);
    console.log(failures ? `${failures} check(s) failed` : "all checks passed");
    process.exit(failures ? 1 : 0);
}

async function waitFor(what, test, seconds = 90) {
    for (let i = 0; i < seconds * 4; i++) {
        if (await test()) return true;
        await sleep(250);
    }
    check(false, `timeout waiting for: ${what}`);
    return false;
}

await waitFor("Chrome", async () => { try { return (await fetch(`http://127.0.0.1:${CHROME_PORT}/json/version`)).ok; } catch { return false; } }, 30);
await waitFor("local server", async () => { try { return (await fetch(BASE)).ok; } catch { return false; } }, 15);

const target = await (await fetch(`http://127.0.0.1:${CHROME_PORT}/json/new?about:blank`, { method: "PUT" })).json();
const socket = new WebSocket(target.webSocketDebuggerUrl);
let lastId = 0;
const waiting = new Map();
const pageErrors = [];
socket.onmessage = event => {
    const message = JSON.parse(event.data);
    if (message.id && waiting.has(message.id)) { waiting.get(message.id)(message.result); waiting.delete(message.id); }
    if (message.method === "Runtime.exceptionThrown") pageErrors.push(message.params.exceptionDetails.text);
};
const send = (method, params = {}) => new Promise(resolve => {
    const id = ++lastId;
    waiting.set(id, resolve);
    socket.send(JSON.stringify({ id, method, params }));
});
await new Promise(resolve => socket.onopen = resolve);
await send("Page.enable"); await send("Runtime.enable"); await send("Network.enable");
await send("Network.setCacheDisabled", { cacheDisabled: true });
const js = async expression => (await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true }))?.result?.value;

async function open(path, width = 1100) {
    await send("Emulation.setDeviceMetricsOverride", { width, height: 900, deviceScaleFactor: 1, mobile: false });
    await send("Page.navigate", { url: `${BASE}#${path}` });
    await send("Page.bringToFront");
    await js("window.staleDocument = true");
    await send("Page.reload", { ignoreCache: true });
    await waitFor(`${path} shown`, () => js(`!window.staleDocument && document.getElementById('page')?.dataset.path === ${JSON.stringify(path)}`), 20);
    return waitFor("Python ready", () => js("document.getElementById('python-status').dataset.state === 'ready'"));
}

async function shot(name) {
    if (!SHOTS) return;
    mkdirSync(SHOTS, { recursive: true });
    const image = await send("Page.captureScreenshot", { format: "png" });
    writeFileSync(join(SHOTS, name), Buffer.from(image.data, "base64"));
}

// Press "Esegui" on the n-th command of the page, optionally with other values.
async function run(n, args = null) {
    await js(`(() => {
        const form = document.querySelectorAll('form.run')[${n}];
        if (${JSON.stringify(args)} !== null) form.querySelector('.run-args').value = ${JSON.stringify(args)};
        form.querySelector('.run-out').textContent = '';
        form.requestSubmit();
    })()`);
    await waitFor("run finished", () => js(`document.querySelectorAll('form.run')[${n}].querySelector('.run-stop').hidden`), 120);
    return js(`document.querySelectorAll('form.run')[${n}].querySelector('.run-out').textContent`);
}

function terminal(script, args) {
    try {
        return execFileSync("python3", [script, ...args], { cwd: ROOT, encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });
    } catch (error) {
        return (error.stdout || "") + (error.stderr || "");
    }
}

// 1. the home page, and a link from it to a lesson
check(await open("README.md"), "home page opens and Python loads");
check((await js("document.querySelector('#page table a').getAttribute('href')")) === "#lessons/00-rule-by-hand/README.md",
    "a link to a lesson stays inside the page");
await shot("home.png");

// 2. every step of every lesson prints what the terminal prints
const folders = ["lessons", "en/lessons"].flatMap(root => readdirSync(join(ROOT, root)).sort().map(name => [root, name]));
for (const [root, name] of folders.filter(([root]) => !ONLY || ONLY === (root.startsWith("en") ? "en" : "it"))) {
    const lesson = root.startsWith("en") ? `en ${name}` : name;
    await open(`${root}/${name}/README.md`);
    const commands = await js(`[...document.querySelectorAll('form.run')].map(f =>
        [f.querySelector('.run-cmd').textContent.replace('python3 ', ''), f.querySelector('.run-args').value])`);
    check(commands.length >= 3, `${lesson}: ${commands.length} runnable steps on the page`);
    for (let n = 0; n < commands.length; n++) {
        const [script, argText] = commands[n];
        const shown = await run(n);
        const expected = terminal(script, argText ? argText.split(/\s+/) : []);
        check(shown === expected && shown.length > 0, `${lesson} step ${n + 1} (${argText || "no values"}): page = terminal`);
    }
    const pictures = await js("[...document.querySelectorAll('#page img')].map(i => i.complete && i.naturalWidth > 0)");
    check(pictures.every(Boolean), `${lesson}: ${pictures.length} picture(s) shown`);
    if (lesson.startsWith("06")) {
        await js("document.querySelectorAll('form.run')[2].scrollIntoView({block: 'start'}); window.scrollBy(0, -70)");
        await shot("lesson-06-step-3.png");
    }
    if (lesson.startsWith("01")) { await js("window.scrollTo(0, 0)"); await shot("lesson-01-top.png"); }
    if (lesson.startsWith("10")) { await js("document.querySelector('#page img').scrollIntoView({block: 'start'}); window.scrollBy(0, -70)"); await shot("lesson-10-figure.png"); }
}
if (ONLY === "it" || ONLY === "en") finish();
await open("lessons/06-learning-rate/README.md");

// 2b. every lesson that has a video shows it, with its steps, its subtitles and the transcript
const pages = ["lessons", "pytorch", "en/lessons", "en/pytorch"].flatMap(chapter => readdirSync(join(ROOT, chapter)).filter(n => /^\d\d-/.test(n)).sort()
    .map(n => [`${chapter}/${n}/README.md`, (chapter.endsWith("pytorch") ? "pytorch-" : "") + n]));
for (const [page, video] of pages) {
    if (!existsSync(join(ROOT, "video", `${video}.mp4`))) { console.log(`--   ${video}: no video yet`); continue; }
    await open(page);
    await waitFor("transcript", () => js("!!document.querySelector('.transcript p')"));
    await waitFor("video ready", () => js("document.querySelector('.video video').readyState >= 1"));
    await js("document.querySelectorAll('.video-steps button')[2].click()");
    await waitFor("jump", () => js("document.querySelector('.video video').currentTime > 5"));
    const seen = await js("(() => { const v = document.querySelector('.video video'); v.pause(); return [v.duration, v.textTracks.length, document.querySelectorAll('.video-steps button').length]; })()");
    const spoken = await js("[document.documentElement.lang, document.querySelector('track[default]').srclang, document.querySelector('.video-steps button').textContent.split(' ')[0]].join()");
    check(spoken === (page.startsWith("en/") ? "en,en,Start" : "it,it,Inizio"), `${page}: the player speaks the language of the page`);
    check(seen[0] > 40 && seen[1] === 2 && seen[2] >= 4, `${video}: plays ${Math.round(seen[0])} s, ${seen[1]} subtitle tracks, ${seen[2]} buttons that jump`);
    if (video.startsWith("00")) { await js("window.scrollTo(0, 0)"); await sleep(800); await shot("video.png"); }
}
await open("lessons/06-learning-rate/README.md");

// 3. a wrong value is refused in the page with the same words as in the terminal
const refused = await run(0, "--lr 0");
check(refused === terminal("lessons/06-learning-rate/lesson.py", ["--lr", "0"]) && refused.includes("deve essere maggiore di 0"),
    "a wrong value is refused with the terminal's own message");

// 4. a run that would take minutes can be stopped, and Python comes back
await js(`(() => {
    const form = document.querySelectorAll('form.run')[0];
    form.querySelector('.run-args').value = '--moves 30000000';
    form.requestSubmit();
})()`);
await waitFor("stop button shown", () => js("!document.querySelectorAll('form.run')[0].querySelector('.run-stop').hidden"), 10);
await sleep(1500);
await js("document.querySelectorAll('form.run')[0].querySelector('.run-stop').click()");
check((await js("document.querySelectorAll('form.run')[0].querySelector('.run-out').textContent")).endsWith("(fermato)\n"),
    "a long run can be stopped");
await waitFor("Python back after a stop", () => js("document.getElementById('python-status').dataset.state === 'ready'"));
check((await run(1, "--lr 0.001 --moves 5")) === terminal("lessons/06-learning-rate/lesson.py", ["--lr", "0.001", "--moves", "5"]),
    "after a stop the next run works");

// 4a. the code opens in a window over the page: in colour, with the new piece marked, closed by Esc
await js("document.querySelector('#page a[href$=\".py\"]').click()");
await waitFor("code window", () => js("!!document.querySelector('dialog.code[open] .line')"), 10);
check(await js("fetch('lessons/06-learning-rate/lesson.py').then(r => r.text()).then(t => [...document.querySelectorAll('dialog.code .line')].map(l => l.textContent.trimEnd()).join('\\n') === t.trimEnd())"),
    "the code window shows the whole lesson.py");
check(await js("document.querySelectorAll('.code .line.new').length > 5 && document.querySelectorAll('.code .py-keyword').length > 10"), "in colour, with the new piece marked");
await js("document.querySelector('.code-new').click()");
check(await js("(() => { const p = document.querySelector('.code pre').getBoundingClientRect(), l = document.querySelector('.line.new').getBoundingClientRect(); return l.top >= p.top && l.top < p.top + 60; })()"), "the button goes to the new piece");
await shot("code.png");
await send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: "dark" }] });
await shot("code-dark.png");
await send("Emulation.setEmulatedMedia", { features: [] });
for (const type of ["keyDown", "keyUp"]) await send("Input.dispatchKeyEvent", { type, key: "Escape", code: "Escape", windowsVirtualKeyCode: 27 });
await waitFor("code window closed", () => js("!document.querySelector('dialog.code')"), 5);
check(await js("document.activeElement.matches('a[href$=\".py\"]')"), "Esc closes it and the keyboard is back on the link");

// 4b. the language link leads to the same lesson in the other language, and back
await js("document.getElementById('nav-language').click()");
await waitFor("English page", () => js("document.getElementById('page').dataset.path === 'en/lessons/06-learning-rate/README.md'"), 10);
check((await js("[document.getElementById('nav-home').textContent, document.querySelector('.run button').textContent, document.getElementById('python-status').textContent].join(' | ')"))
    === "My first model | ▶ Run | Python: ready", "the English page speaks English all around");
await shot("lesson-06-en.png");
await js("document.getElementById('nav-language').click()");
check(await waitFor("Italian page", () => js("document.getElementById('page').dataset.path === 'lessons/06-learning-rate/README.md'"), 10), "and the link goes back to Italian");

// 5. a narrow screen, and no errors in the page
await open("lessons/02-loss/README.md", 400);
check(await js("document.documentElement.scrollWidth <= window.innerWidth"), "no sideways scrolling on a 400 px screen");
await shot("lesson-02-narrow.png");
await js("document.querySelector('#page a[href$=\".py\"]').click()");
await waitFor("code window", () => js("!!document.querySelector('dialog.code[open] .line')"), 10);
check(await js("document.querySelector('dialog.code').getBoundingClientRect().right <= window.innerWidth && document.querySelector('.code-copy').getBoundingClientRect().bottom <= window.innerHeight"), "the code window fits a 400 px screen");
await shot("code-narrow.png");
await open("en/README.md", 400);
check(await js("document.documentElement.scrollWidth <= window.innerWidth"), "no sideways scrolling on the English home page either");

finish();
