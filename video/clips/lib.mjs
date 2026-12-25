// Turns a lesson's script (a list of scenes) into a clip for the recorder
// (qemu-iso-lab tools/tour/rec.mjs). A scene is a line of narration plus what
// happens on screen while it is spoken:
//   { id, it, en, label?, do? }   label = a chapter button on the page
// The voice is generated before the take (video/make.py voice), so every scene
// stays on screen exactly as long as its line lasts.
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SITE = "http://127.0.0.1:8000/";
const PAUSE = 450; // breath between two lines, ms
const dry = process.argv.includes("--dry");

function voiceSeconds(name) {
    try { return JSON.parse(readFileSync(join(HERE, "..", "build", name, "durations.json"), "utf8")); }
    catch { return {}; }
}

const STYLE = `
    html { font-size: 165% !important; scrollbar-width: none; }
    .bar { display: none !important; }
    .video { display: none !important; }
    .spot { outline: 5px solid #e0a030 !important; outline-offset: 8px; border-radius: 8px; }
    .run-out { max-height: none !important; }
    .run-out .hit { background: #7a4a10; display: inline-block; min-width: 100%; }`;

// Short form for a scene: s("id", "chapter or empty", "italiano", "english", a => a.step(1))
export const s = (id, label, it, en, act) => ({ id, it, en, ...(label && { label }), ...(act && { do: act }) });

export function makeClip(name, title, scenes, page = `lessons/${name}`) {
    const seconds = voiceSeconds(name);
    const cues = scenes.map(({ id, it, en }) => ({ id, it, en }));

    async function setup(d) {
        await d.page.goto("about:blank");
        await d.page.goto(`${SITE}#${page}/README.md`);
        await d.page.waitForFunction(() => document.getElementById("python-status")?.dataset.state === "ready", null, { timeout: 90000 });
        await d.page.addStyleTag({ content: STYLE });
        await d.page.evaluate(() => { const p = document.querySelector("main h1 + p"); if (p) p.innerHTML = p.innerHTML.replace(/ · 🎬.*$/s, ""); });
        await d.page.waitForFunction(() => [...document.images].every(i => i.complete));
        await d.page.evaluate(() => window.scrollTo(0, 0));
        d.vm("DISPLAY=:0 ~/lab/video/mv.py 1560 860 0.1");
        await d.sleep(500);
    }

    async function run(d) {
        const a = actions(d);
        for (const scene of scenes) {
            await d.cue(scene.id);
            const started = Date.now();
            if (scene.do) await scene.do(a);
            const hold = dry ? 0 : (seconds[scene.id] || 0) * 1000 + PAUSE - (Date.now() - started);
            if (hold > 0) await d.sleep(hold);
        }
    }
    return { title: { it: title, en: title }, cues, setup, run };
}

function actions(d) {
    const p = () => d.page;

    // Scroll smoothly until the element sits near the top, and draw a frame round it.
    async function bring(handle, { frame = true, at = 0.12 } = {}) {
        await p().evaluate(([el, frame, at]) => new Promise(done => {
            document.querySelectorAll(".spot").forEach(e => e.classList.remove("spot"));
            const closed = el.closest("details:not([open])");
            if (closed) closed.open = true;
            if (frame) el.classList.add("spot");
            const box = el.getBoundingClientRect();
            const room = innerHeight - box.height;
            const top = Math.max(20, Math.min(innerHeight * at, Math.max(20, room / 2)));
            const from = scrollY, to = Math.max(0, Math.min(from + box.top - top, document.body.scrollHeight - innerHeight));
            const t0 = performance.now(), ms = Math.min(1100, 350 + Math.abs(to - from) * 0.6);
            const step = t => {
                const k = Math.min(1, (t - t0) / ms), e = k < 0.5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
                scrollTo(0, from + (to - from) * e);
                k < 1 ? requestAnimationFrame(step) : done();
            };
            requestAnimationFrame(step);
        }), [handle, frame, at]);
    }

    const find = async (selector, text) => {
        const locator = text ? p().locator(selector, { hasText: text }).first() : p().locator(selector).first();
        const handle = await locator.elementHandle({ timeout: 5000 });
        if (!handle) throw new Error(`not on the page: ${selector} ${text || ""}`);
        return handle;
    };
    const form = n => p().locator("form.run").nth(n - 1);

    return {
        d,
        // The paragraph, list item, table or code block that contains this text.
        text: async (text, options) => bring(await find("main p, main li, main table, main pre", text), options),
        heading: async text => bring(await find("main h1, main h2", text), { frame: false, at: 0.05 }),
        picture: async (n = 1) => bring(await p().locator("main figure").nth(n - 1).elementHandle()),
        table: async (n = 1) => bring(await p().locator("main table").nth(n - 1).elementHandle()),
        code: async text => bring(await find("main pre", text)),
        top: async () => { await p().evaluate(() => { document.querySelectorAll(".spot").forEach(e => e.classList.remove("spot")); scrollTo({ top: 0, behavior: "smooth" }); }); },

        // Bring step n into view: its sentence and its command.
        step: async n => bring(await form(n).evaluateHandle(el => el.previousElementSibling || el), { at: 0.05 }),

        // Press "Esegui" on step n; with `args`, first type other values in the box.
        async press(n, args = null) {
            await p().evaluate(() => document.querySelectorAll(".spot").forEach(e => e.classList.remove("spot")));
            if (args !== null) {
                await d.click(form(n).locator(".run-args"));
                await d.key("ctrl+a");
                await d.type(args, 60);
                await d.sleep(300);
            }
            await d.click(form(n).locator("button[type=submit]"));
            await p().waitForFunction(i => document.querySelectorAll("form.run")[i].querySelector(".run-stop").hidden, n - 1, { timeout: 120000 });
            const box = await form(n).elementHandle();
            await bring(box, { frame: false, at: 0.04 });
            d.vm("DISPLAY=:0 ~/lab/video/mv.py 1560 860 0.3");
        },

        // Colour the lines of step n's output that contain one of these texts.
        async mark(n, ...texts) {
            const found = await p().evaluate(([i, texts]) => {
                const out = document.querySelectorAll("form.run")[i].querySelector(".run-out");
                const lines = out.textContent.replace(/\n$/, "").split("\n");
                let hits = 0;
                out.replaceChildren(...lines.flatMap(line => {
                    const span = document.createElement("span");
                    span.textContent = line || " ";
                    if (texts.some(t => line.includes(t))) { span.className = "hit"; hits++; }
                    return [span, "\n"];
                }));
                const last = [...out.querySelectorAll(".hit")].pop();
                if (last && last.getBoundingClientRect().bottom > innerHeight - 30) {
                    scrollBy({ top: last.getBoundingClientRect().bottom - innerHeight + 60, behavior: "smooth" });
                }
                return hits;
            }, [n - 1, texts]);
            if (!found) throw new Error(`step ${n}: no output line with ${texts.join(" | ")}`);
        },
        // Open the n-th "what you should see" box and colour some of its lines.
        async expected(n, ...texts) {
            const box = await p().locator("main details:not(.transcript)").nth(n - 1).elementHandle();
            const hits = await p().evaluate(([el, texts]) => {
                el.open = true;
                const pre = el.querySelector("pre");
                let hits = 0;
                pre.replaceChildren(...pre.textContent.split("\n").flatMap(line => {
                    const span = document.createElement("span");
                    span.textContent = line || " ";
                    if (texts.some(t => line.includes(t))) { Object.assign(span.style, { background: "#7a4a10", color: "#fff" }); hits++; }
                    return [span, "\n"];
                }));
                return hits;
            }, [box, texts]);
            if (texts.length && !hits) throw new Error(`box ${n}: no line with ${texts.join(" | ")}`);
            await bring(box, { frame: false, at: 0.1 });
        },
        output: async n => bring(await form(n).elementHandle(), { frame: false, at: 0.04 }),
        wait: ms => d.sleep(dry ? 0 : ms),
    };
}
