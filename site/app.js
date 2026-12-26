// The page: shows the Markdown lessons of the repo and makes every command
// in them runnable. The address after "#" is the path of a Markdown file.

import { render } from "./markdown.js";
import { highlight, newLines } from "./highlight.js";

// The Italian pages are at the root of the repo; the English ones have the same path under en/.
const WORDS = {
    it: {
        title: "Il mio primo modello", glossary: "Glossario", nav: "Navigazione",
        loading: "Python: lo sto caricando…", ready: "Python: pronto",
        failed: "Python non si è caricato (serve la rete). Ricarica la pagina.",
        missing: "non trovo", values: "Valori da passare al comando", run: "Esegui", stop: "Ferma", stopped: "(fermato)",
        noVideo: "video non ancora girato", videoAbove: "il video è qui sopra", video: "Video della lezione",
        jump: "Vai a un punto del video", transcript: "Trascrizione del video",
        notFound: (path, home) => `# Pagina non trovata\n\nNon trovo \`${path}\`. [Torna all'inizio](${home}).`,
        chapter: label => label,
        code: "Il codice", lines: n => `${n} righe`, newPiece: "Vai al pezzo nuovo", copy: "Copia", copied: "Copiato", close: "Chiudi",
        legend: "In evidenza: il pezzo nuovo di questa lezione.",
    },
    en: {
        title: "My first model", glossary: "Glossary", nav: "Navigation",
        loading: "Python: loading…", ready: "Python: ready",
        failed: "Python did not load (it needs the network). Reload the page.",
        missing: "cannot find", values: "Values to pass to the command", run: "Run", stop: "Stop", stopped: "(stopped)",
        noVideo: "video not filmed yet", videoAbove: "the video is above (Italian voice, English subtitles)", video: "Video of the lesson",
        jump: "Go to a point in the video", transcript: "Transcript of the video",
        notFound: (path, home) => `# Page not found\n\nI cannot find \`${path}\`. [Back to the start](${home}).`,
        code: "The code", lines: n => `${n} lines`, newPiece: "Go to the new piece", copy: "Copy", copied: "Copied", close: "Close",
        legend: "Highlighted: the new piece of this lesson.",
        chapter: label => ({ "Inizio": "Start", "L'idea": "The idea", "In breve": "In short", "Cosa manca": "What it lacks",
            "Si prepara": "Setting up" })[label] || label.replace("Passo", "Step"),
    },
};
let lang = "it";
let words = WORDS.it;
const main = document.getElementById("page");
const status = document.getElementById("python-status");

// --- Python ---------------------------------------------------------------

let worker;
let pythonReady = false;
let current = null; // the run in progress: { id, finish }
let nextId = 1;

function setStatus(state) {
    status.dataset.state = state;
    status.textContent = words[state];
}

function refreshButtons() {
    for (const button of document.querySelectorAll(".run button[type=submit]")) {
        button.disabled = !pythonReady || current !== null;
    }
}

function startPython() {
    pythonReady = false;
    setStatus("loading");
    worker = new Worker("site/py-worker.js", { type: "module" });
    worker.onmessage = event => {
        const message = event.data;
        if (message.type === "ready") {
            pythonReady = true;
            setStatus("ready");
        } else if (message.type === "failed") {
            setStatus("failed");
        } else if (current && message.id === current.id) {
            if (message.type === "out") current.write(message.text);
            if (message.type === "done") current.finish();
        }
        refreshButtons();
    };
    worker.onerror = () => setStatus("failed");
    refreshButtons();
}

const sources = new Map();
async function lessonSource(script) {
    if (!sources.has(script)) {
        const response = await fetch(script, { cache: "no-cache" });
        if (!response.ok) throw new Error(`${words.missing} ${script}`);
        sources.set(script, await response.text());
    }
    return sources.get(script);
}

// --- a runnable command ---------------------------------------------------

function hydrate(box) {
    const script = box.dataset.script;
    const form = document.createElement("form");
    form.className = "run";
    form.innerHTML = `
        <label class="run-line">
            <span class="run-cmd">python3 ${script}</span>
            <input class="run-args" type="text" spellcheck="false" autocapitalize="off" autocomplete="off"
                   aria-label="${words.values}">
        </label>
        <div class="run-buttons">
            <button type="submit">▶ ${words.run}</button>
            <button type="button" class="run-stop" hidden>■ ${words.stop}</button>
        </div>
        <pre class="run-out" aria-live="polite" hidden></pre>`;
    const input = form.querySelector(".run-args");
    const stop = form.querySelector(".run-stop");
    const out = form.querySelector(".run-out");
    input.value = box.dataset.args;

    form.addEventListener("submit", async event => {
        event.preventDefault();
        if (!pythonReady || current) return;
        const args = input.value.trim() ? input.value.trim().split(/\s+/) : [];
        let text = "";
        let pending = false;
        const paint = () => { pending = false; out.textContent = text; };
        out.hidden = false;
        out.textContent = "";
        stop.hidden = false;
        current = {
            id: nextId++,
            write(chunk) {
                text += chunk;
                if (!pending) { pending = true; requestAnimationFrame(paint); }
            },
            finish(note = "") {
                text += note;
                paint();
                stop.hidden = true;
                current = null;
                refreshButtons();
            },
        };
        refreshButtons();
        try {
            worker.postMessage({ id: current.id, source: await lessonSource(script), args });
        } catch (error) {
            current.finish(String(error.message || error) + "\n");
        }
    });

    stop.addEventListener("click", () => {
        if (!current) return;
        worker.terminate();
        current.finish(`${words.stopped}\n`);
        startPython();
    });

    box.replaceWith(form);
}

// --- pages ------------------------------------------------------------------

function currentPath() {
    const path = decodeURIComponent(location.hash.slice(1));
    return /^[\w./-]+\.md$/.test(path) && !path.includes("..") ? path : "README.md";
}

function fixLinks(path) {
    const base = new URL(path, "http://repo/");
    for (const link of main.querySelectorAll("a[href]")) {
        const href = link.getAttribute("href");
        if (/^[a-z]+:/i.test(href)) {
            link.target = "_blank";
            link.rel = "noopener";
            continue;
        }
        const target = new URL(href, base).pathname.slice(1);
        link.setAttribute("href", target.endsWith(".md") ? "#" + target : target);
    }
    for (const image of main.querySelectorAll("img[src]")) {
        image.setAttribute("src", new URL(image.getAttribute("src"), base).pathname.slice(1));
    }
}

// --- the video of a lesson ------------------------------------------------------
// A link to an .mp4 becomes a player, with one button per step (from the
// .chapters.json next to it) and the transcript (from the subtitles in the language of the page).

const clock = seconds => `${Math.floor(seconds / 60)}:${String(Math.floor(seconds % 60)).padStart(2, "0")}`;

function cueTexts(vtt) {
    return vtt.replace(/\r/g, "").split("\n\n")
        .map(block => block.split("\n"))
        .filter(lines => lines.some(line => line.includes("-->")))
        .map(lines => lines.slice(lines.findIndex(line => line.includes("-->")) + 1).join(" ").trim())
        .filter(Boolean);
}

async function hydrateVideo(link, path) {
    const source = link.getAttribute("href");
    const base = source.replace(/\.mp4$/, "");
    const stillHere = () => main.dataset.path === path && link.isConnected;
    let there = false, version = "";
    try {
        const response = await fetch(source, { method: "HEAD", cache: "no-cache" });
        there = response.ok;
        // the date in the address: a video made again is never taken from the browser's memory
        version = `?v=${Date.parse(response.headers.get("Last-Modified")) || 0}`;
    } catch {}
    if (!stillHere()) return;
    if (!there) {
        link.replaceWith(`🎬 ${words.noVideo}`);
        return;
    }
    link.replaceWith(`🎬 ${words.videoAbove}`);

    const box = document.createElement("section");
    box.className = "video";
    box.setAttribute("aria-label", words.video);
    box.innerHTML = `
        <video controls preload="metadata" playsinline>
            <source src="${source}${version}" type="video/mp4">
            <track kind="subtitles" srclang="it" label="Italiano" src="${base}.it.vtt${version}"${lang === "it" ? " default" : ""}>
            <track kind="subtitles" srclang="en" label="English" src="${base}.en.vtt${version}"${lang === "en" ? " default" : ""}>
        </video>
        <div class="video-steps" role="group" aria-label="${words.jump}"></div>`;
    const video = box.querySelector("video");
    main.querySelector("h1").after(box);

    try {
        const chapters = await (await fetch(`${base}.chapters.json`, { cache: "no-cache" })).json();
        if (!box.isConnected) return;
        for (const chapter of chapters) {
            const button = document.createElement("button");
            button.type = "button";
            button.textContent = `${words.chapter(chapter.label)} · ${clock(chapter.t)}`;
            button.addEventListener("click", () => { video.currentTime = chapter.t; video.play().catch(() => {}); });
            box.querySelector(".video-steps").append(button);
        }
    } catch {}

    try {
        const texts = cueTexts(await (await fetch(`${base}.${lang}.vtt`, { cache: "no-cache" })).text());
        if (!box.isConnected || !texts.length) return;
        const transcript = document.createElement("details");
        transcript.className = "transcript";
        const summary = document.createElement("summary");
        summary.textContent = words.transcript;
        transcript.append(summary);
        for (const text of texts) {
            const line = document.createElement("p");
            line.textContent = text;
            transcript.append(line);
        }
        main.append(transcript);
    } catch {}
}

// Everything around the lesson speaks the language of the page, and links to the same page in the other one.
function setLanguage(path) {
    lang = path.startsWith("en/") ? "en" : "it";
    words = WORDS[lang];
    const here = lang === "en" ? "en/" : "";
    document.documentElement.lang = lang;
    document.querySelector(".bar").setAttribute("aria-label", words.nav);
    const [home, glossary, other] = ["nav-home", "nav-glossary", "nav-language"].map(id => document.getElementById(id));
    home.textContent = words.title;
    home.href = `#${here}README.md`;
    glossary.textContent = words.glossary;
    glossary.href = `#${here}glossary.md`;
    other.textContent = lang === "en" ? "Italiano" : "English";
    other.lang = other.hreflang = lang === "en" ? "it" : "en";
    other.href = lang === "en" ? `#${path.slice(3)}` : `#en/${path}`;
    status.textContent = words[status.dataset.state];
}

// --- the code of a lesson ---------------------------------------------------------
// A click on a link to a .py file opens it in a window over the page, in colour. The link
// still works as a link (middle click, "open in a new tab"), and if the file can't be read.

async function openCode(link) {
    const path = link.getAttribute("href");
    let source;
    try {
        source = await lessonSource(path);
    } catch {
        location.href = path;
        return;
    }
    const fresh = newLines(source);
    const lines = highlight(source).map((html, n) => {
        const isNew = fresh && n + 1 >= fresh[0] && n + 1 <= fresh[1];
        return `<span class="line${isNew ? " new" : ""}" data-n="${n + 1}">${html || " "}</span>`;
    });
    const box = document.createElement("dialog");
    box.className = "code";
    box.setAttribute("aria-labelledby", "code-title");
    box.innerHTML = `
        <header>
            <div><h2 id="code-title">${words.code}</h2><p>${path} · ${words.lines(lines.length)}</p></div>
            <button type="button" class="code-close" aria-label="${words.close}" title="${words.close}">✕</button>
        </header>
        <pre tabindex="0" aria-label="${path}"><code>${lines.join("")}</code></pre>
        <footer>
            ${fresh ? `<p>${words.legend}</p><button type="button" class="code-new">${words.newPiece}</button>` : ""}
            <button type="button" class="code-copy">${words.copy}</button>
        </footer>`;
    box.querySelector(".code-close").addEventListener("click", () => box.close());
    box.addEventListener("click", event => { if (event.target === box) box.close(); });   // a click outside the window
    box.addEventListener("close", () => { box.remove(); link.focus({ preventScroll: true }); });
    box.querySelector(".code-new")?.addEventListener("click", () => {
        const pre = box.querySelector("pre");
        pre.scrollTop = box.querySelector(".line.new").offsetTop - pre.offsetTop - 12;
    });
    const copy = box.querySelector(".code-copy");
    copy.addEventListener("click", async () => {
        try { await navigator.clipboard.writeText(source); copy.textContent = words.copied; } catch {}
    });
    document.body.append(box);
    box.showModal();
    box.querySelector("pre").focus();
}

main.addEventListener("click", event => {
    const link = event.target.closest('a[href$=".py"]');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    openCode(link);
});

async function show() {
    document.querySelector("dialog.code")?.close();
    const path = currentPath();
    setLanguage(path);
    let markdown;
    try {
        const response = await fetch(path, { cache: "no-cache" });
        if (!response.ok) throw new Error(response.status);
        markdown = await response.text();
    } catch {
        markdown = words.notFound(path, "/" + (lang === "en" ? "en/" : "") + "README.md");
    }
    main.dataset.path = path;
    main.innerHTML = render(markdown);
    fixLinks(path);
    main.querySelectorAll("div.run").forEach(hydrate);
    main.querySelectorAll('a[href$=".mp4"]').forEach(link => hydrateVideo(link, path));
    refreshButtons();
    const title = main.querySelector("h1");
    document.title = title ? `${title.textContent} · ${words.title}` : words.title;
    window.scrollTo(0, 0);
    main.focus({ preventScroll: true });
}

window.addEventListener("hashchange", show);
startPython();
show();
