// The page: shows the Markdown lessons of the repo and makes every command
// in them runnable. The address after "#" is the path of a Markdown file.

import { render } from "./markdown.js";

const HOME = "README.md";
const main = document.getElementById("page");
const status = document.getElementById("python-status");

// --- Python ---------------------------------------------------------------

let worker;
let pythonReady = false;
let current = null; // the run in progress: { id, finish }
let nextId = 1;

function setStatus(state, text) {
    status.dataset.state = state;
    status.textContent = text;
}

function refreshButtons() {
    for (const button of document.querySelectorAll(".run button[type=submit]")) {
        button.disabled = !pythonReady || current !== null;
    }
}

function startPython() {
    pythonReady = false;
    setStatus("loading", "Python: lo sto caricando…");
    worker = new Worker("site/py-worker.js", { type: "module" });
    worker.onmessage = event => {
        const message = event.data;
        if (message.type === "ready") {
            pythonReady = true;
            setStatus("ready", "Python: pronto");
        } else if (message.type === "failed") {
            setStatus("failed", "Python non si è caricato (serve la rete). Ricarica la pagina.");
        } else if (current && message.id === current.id) {
            if (message.type === "out") current.write(message.text);
            if (message.type === "done") current.finish();
        }
        refreshButtons();
    };
    worker.onerror = () => setStatus("failed", "Python non si è caricato (serve la rete). Ricarica la pagina.");
    refreshButtons();
}

const sources = new Map();
async function lessonSource(script) {
    if (!sources.has(script)) {
        const response = await fetch(script, { cache: "no-cache" });
        if (!response.ok) throw new Error(`non trovo ${script}`);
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
                   aria-label="Valori da passare al comando">
        </label>
        <div class="run-buttons">
            <button type="submit">▶ Esegui</button>
            <button type="button" class="run-stop" hidden>■ Ferma</button>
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
        current.finish("(fermato)\n");
        startPython();
    });

    box.replaceWith(form);
}

// --- pages ------------------------------------------------------------------

function currentPath() {
    const path = decodeURIComponent(location.hash.slice(1));
    return /^[\w./-]+\.md$/.test(path) && !path.includes("..") ? path : HOME;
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
// .chapters.json next to it) and the transcript (from the Italian subtitles).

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
    let there = false;
    try { there = (await fetch(source, { method: "HEAD" })).ok; } catch {}
    if (!stillHere()) return;
    if (!there) {
        link.replaceWith("🎬 video non ancora girato");
        return;
    }
    link.replaceWith("🎬 il video è qui sopra");

    const box = document.createElement("section");
    box.className = "video";
    box.setAttribute("aria-label", "Video della lezione");
    box.innerHTML = `
        <video controls preload="metadata" playsinline>
            <source src="${source}" type="video/mp4">
            <track kind="subtitles" srclang="it" label="Italiano" src="${base}.it.vtt" default>
            <track kind="subtitles" srclang="en" label="English" src="${base}.en.vtt">
        </video>
        <div class="video-steps" role="group" aria-label="Vai a un punto del video"></div>`;
    const video = box.querySelector("video");
    main.querySelector("h1").after(box);

    try {
        const chapters = await (await fetch(`${base}.chapters.json`)).json();
        if (!box.isConnected) return;
        for (const chapter of chapters) {
            const button = document.createElement("button");
            button.type = "button";
            button.textContent = `${chapter.label} · ${clock(chapter.t)}`;
            button.addEventListener("click", () => { video.currentTime = chapter.t; video.play().catch(() => {}); });
            box.querySelector(".video-steps").append(button);
        }
    } catch {}

    try {
        const texts = cueTexts(await (await fetch(`${base}.it.vtt`)).text());
        if (!box.isConnected || !texts.length) return;
        const transcript = document.createElement("details");
        transcript.className = "transcript";
        const summary = document.createElement("summary");
        summary.textContent = "Trascrizione del video";
        transcript.append(summary);
        for (const text of texts) {
            const line = document.createElement("p");
            line.textContent = text;
            transcript.append(line);
        }
        main.append(transcript);
    } catch {}
}

async function show() {
    const path = currentPath();
    let markdown;
    try {
        const response = await fetch(path, { cache: "no-cache" });
        if (!response.ok) throw new Error(response.status);
        markdown = await response.text();
    } catch {
        markdown = `# Pagina non trovata\n\nNon trovo \`${path}\`. [Torna all'inizio](${HOME}).`;
    }
    main.dataset.path = path;
    main.innerHTML = render(markdown);
    fixLinks(path);
    main.querySelectorAll("div.run").forEach(hydrate);
    main.querySelectorAll('a[href$=".mp4"]').forEach(link => hydrateVideo(link, path));
    refreshButtons();
    const title = main.querySelector("h1");
    document.title = title ? `${title.textContent} · Il mio primo modello` : "Il mio primo modello";
    window.scrollTo(0, 0);
    main.focus({ preventScroll: true });
}

window.addEventListener("hashchange", show);
startPython();
show();
