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

for (const lesson of lessons) {
    test(`lesson ${lesson}: every step can be run, nothing is left unrendered`, () => {
        const markdown = readFileSync(join(ROOT, "lessons", lesson, "README.md"), "utf8");
        const html = render(markdown);
        const steps = count(markdown, /^\*\*Passo \d+\.\*\*/gm);
        assert.ok(steps >= 3, "a lesson has at least three steps");
        assert.equal(count(html, /class="run"/g), steps, "one runnable command per step");
        assert.ok(html.includes(`data-script="lessons/${lesson}/lesson.py"`), "commands run this lesson's file");
        assert.equal(count(html, /<details>/g), count(html, /<\/details>/g));
        const outsideCode = html.replace(/<pre>[\s\S]*?<\/pre>/g, "").replace(/<code>[\s\S]*?<\/code>/g, "");
        assert.ok(!/\*\*|```|\]\(|<!--/.test(outsideCode), "leftover Markdown in the page");
        assert.ok(!/<pre><code><\/code><\/pre>/.test(html), "an expected box is empty: run tools/fill-expected.py");
        assert.equal(count(markdown, /^## Dove siamo$/gm) + count(markdown, /^## Proviamo$/gm) + count(markdown, /^## Le parole nuove$/gm), 3,
            "a lesson has its fixed sections");
        for (const [, picture] of markdown.matchAll(/^!\[[^\]]*\]\(([^)]+)\)/gm)) {
            assert.ok(existsSync(join(ROOT, "lessons", lesson, picture)), `missing picture ${picture}`);
        }
    });
}

for (const lesson of readdirSync(join(ROOT, "pytorch")).filter(name => /^\d\d-/.test(name))) {
    test(`pytorch ${lesson}: readable on the page, never run by it`, () => {
        const markdown = readFileSync(join(ROOT, "pytorch", lesson, "README.md"), "utf8");
        const html = render(markdown);
        assert.equal(count(html, /class="run"/g), 0, "PyTorch does not run in the browser");
        assert.equal(count(markdown, /^\*\*Passo \d+\.\*\*/gm), count(markdown, /<!-- expected/g), "one real output per step");
        assert.ok(!/<!-- expected[^>]*-->\n```\n```/.test(markdown), "an expected box is empty: run make expected-pytorch");
        const outsideCode = html.replace(/<pre>[\s\S]*?<\/pre>/g, "").replace(/<code>[\s\S]*?<\/code>/g, "");
        assert.ok(!/\*\*|```|\]\(|<!--/.test(outsideCode), "leftover Markdown in the page");
    });
}

for (const page of ["README.md", "glossary.md"]) {
    test(`${page} renders with nothing left over`, () => {
        const html = render(readFileSync(join(ROOT, page), "utf8"));
        const outsideCode = html.replace(/<pre>[\s\S]*?<\/pre>/g, "").replace(/<code>[\s\S]*?<\/code>/g, "");
        assert.ok(!/\*\*|```|\]\(/.test(outsideCode), "leftover Markdown in the page");
        assert.ok(!html.includes('class="run"') || page !== "glossary.md");
    });
}
