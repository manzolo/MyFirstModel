// The page renders the same Markdown the repo shows. These checks keep the
// lessons inside what site/markdown.js understands.
// Usage: node --test tests/site.test.mjs

import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { render, inline } from "../site/markdown.js";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const lessons = readdirSync(join(ROOT, "lessons")).sort();
const LANGUAGES = [
    { root: "", step: "Passo", sections: ["Dove siamo", "Proviamo", "Le parole nuove"] },
    { root: "en/", step: "Step", sections: ["Where we are", "Let's try", "The new words"] },
];
const pytorch = readdirSync(join(ROOT, "pytorch")).filter(name => /^\d\d-/.test(name)).sort();
const count = (text, pattern) => (text.match(pattern) || []).length;

test("inline: known input, expected output", () => {
    assert.equal(inline("a **peso** e *loss*"), "a <strong>peso</strong> e <em>loss</em>");
    assert.equal(inline("file [`lesson.py`](lesson.py)"), 'file <a href="lesson.py"><code>lesson.py</code></a>');
    assert.equal(inline("il quadrato `x ** 2` e `a * b`"), "il quadrato <code>x ** 2</code> e <code>a * b</code>");
    assert.equal(inline("git clone <questo repo>"), "git clone &lt;questo repo&gt;");
});

test("blocks: known input, expected output", () => {
    assert.equal(render("# Titolo\n\nUna riga\nche continua."), "<h1>Titolo</h1>\n<p>Una riga che continua.</p>");
    assert.equal(render("- uno\n  ancora uno\n- due"), "<ul><li>uno ancora uno</li><li>due</li></ul>");
    assert.equal(render("| a | b |\n|---|---|\n| 1 | 2 |"),
        "<table><thead><tr><th>a</th><th>b</th></tr></thead><tbody><tr><td>1</td><td>2</td></tr></tbody></table>");
    assert.equal(render("```\nif a < b:\n    pass\n```"), "<pre><code>if a &lt; b:\n    pass</code></pre>");
});

test("pictures, and comments left for whoever edits the lesson", () => {
    assert.equal(render("![una valle](valley.svg)"), '<figure><img src="valley.svg" alt="una valle"></figure>');
    assert.equal(render("prima\n\n<!-- expected head=6 -->\ndopo"), "<p>prima</p>\n<p>dopo</p>");
    assert.equal(render("<details><summary>Atteso</summary>\n\n<!-- expected -->\n```\n42\n```\n</details>"),
        "<details><summary>Atteso</summary><pre><code>42</code></pre></details>");
});

test("a command block becomes runnable, with its arguments", () => {
    assert.equal(render("```\npython3 lessons/03-training/lesson.py --lr 0.04 --steps 6\n```"),
        '<div class="run" data-script="lessons/03-training/lesson.py" data-args="--lr 0.04 --steps 6"></div>');
    assert.equal(render("```\npython3 lessons/00-one-weight/lesson.py\n```"),
        '<div class="run" data-script="lessons/00-one-weight/lesson.py" data-args=""></div>');
});

test("what must not become runnable stays text", () => {
    // more than one line, a path outside lessons/, and anything inside an "expected" box
    assert.ok(!render("```\ncd MyFirstModel\npython3 lessons/00-one-weight/lesson.py\n```").includes('class="run"'));
    assert.ok(!render("```\npython3 ../../etc/lesson.py\n```").includes('class="run"'));
    assert.ok(!render("<details><summary>Atteso</summary>\n\n```\npython3 lessons/01-loss/lesson.py\n```\n</details>")
        .includes('class="run"'));
});

const outsideCode = html => html.replace(/<pre>[\s\S]*?<\/pre>/g, "").replace(/<code>[\s\S]*?<\/code>/g, "");

for (const { root, step, sections } of LANGUAGES) {
    const steps = markdown => count(markdown, new RegExp(`^\\*\\*${step} \\d+\\.\\*\\*`, "gm"));

    for (const lesson of lessons) {
        test(`lesson ${root}${lesson}: every step can be run, nothing is left unrendered`, () => {
            const markdown = readFileSync(join(ROOT, root, "lessons", lesson, "README.md"), "utf8");
            const html = render(markdown);
            assert.ok(steps(markdown) >= 3, "a lesson has at least three steps");
            assert.equal(count(html, /class="run"/g), steps(markdown), "one runnable command per step");
            assert.equal(count(html, new RegExp(`data-script="${root}lessons/${lesson}/lesson.py"`, "g")), steps(markdown),
                "commands run this lesson's file, in this language");
            assert.equal(count(html, /<details>/g), count(html, /<\/details>/g));
            assert.ok(!/\*\*|```|\]\(|<!--/.test(outsideCode(html)), "leftover Markdown in the page");
            assert.ok(!/<pre><code><\/code><\/pre>/.test(html), "an expected box is empty: run tools/fill-expected.py");
            for (const section of sections) assert.equal(markdown.split("\n").filter(line => line === `## ${section}`).length, 1, section);
        });
    }

    for (const lesson of pytorch) {
        test(`${root}pytorch ${lesson}: readable on the page, never run by it`, () => {
            const markdown = readFileSync(join(ROOT, root, "pytorch", lesson, "README.md"), "utf8");
            const html = render(markdown);
            assert.equal(count(html, /class="run"/g), 0, "PyTorch does not run in the browser");
            assert.equal(steps(markdown), count(markdown, /<!-- expected/g), "one real output per step");
            assert.ok(!/<!-- expected[^>]*-->\n```\n```/.test(markdown), "an expected box is empty: run make expected-pytorch");
            assert.ok(!/\*\*|```|\]\(|<!--/.test(outsideCode(html)), "leftover Markdown in the page");
        });
    }
}

const pages = LANGUAGES.flatMap(({ root }) => [`${root}README.md`, `${root}glossary.md`,
    ...lessons.map(name => `${root}lessons/${name}/README.md`), ...pytorch.map(name => `${root}pytorch/${name}/README.md`)]);

test("home and glossary render with nothing left over", () => {
    for (const page of pages.filter(page => /^(en\/)?(README|glossary)\.md$/.test(page))) {
        assert.ok(!/\*\*|```|\]\(/.test(outsideCode(render(readFileSync(join(ROOT, page), "utf8")))), `leftover Markdown in ${page}`);
    }
});

test("every link and picture of every page leads somewhere, in the same language", () => {
    for (const page of pages) {
        for (const [, target] of readFileSync(join(ROOT, page), "utf8").matchAll(/\]\(([^)\s]+)\)/g)) {
            if (/^[a-z]+:/.test(target) || target.endsWith(".mp4")) continue;   // the videos are not in git
            const path = join(dirname(page), target);
            assert.ok(existsSync(join(ROOT, path)), `${page}: missing ${target}`);
            const crosses = path.endsWith(".md") && path.startsWith("en/") !== page.startsWith("en/");
            assert.ok(!crosses || /^(en\/)?README\.md$/.test(page), `${page}: ${target} goes to the other language`);
        }
        const videos = [...readFileSync(join(ROOT, page), "utf8").matchAll(/\]\(([^)\s]+)\.mp4\)/g)];
        for (const [, video] of videos) assert.ok(existsSync(join(ROOT, dirname(page), `${video}.en.vtt`)), `${page}: missing ${video}`);
    }
});
