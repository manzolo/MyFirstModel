// A small Markdown renderer for the lesson pages. No dependencies.
// It understands only what the lessons use: headings, paragraphs, "- " lists,
// tables, fenced code, <details><summary> blocks, a picture alone on its line,
// **bold**, *italic*, `code` and [links](url). Lines starting with <!-- are skipped. A fenced block holding one "python3 lessons/.../lesson.py"
// line becomes a runnable command (a <div class="run"> the page fills in).

const RUN = /^python3 ((?:en\/)?lessons\/[\w-]+\/lesson\.py)(?: (.*))?$/;

export function escapeHtml(text) {
    return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

export function inline(text) {
    const spans = [];
    let s = text.replace(/`([^`]+)`/g, (_, code) => {
        spans.push(`<code>${escapeHtml(code)}</code>`);
        return `\u0000${spans.length - 1}\u0000`;
    });
    s = escapeHtml(s);
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, '<a href="$2">$1</a>');
    s = s.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*\s][^*]*)\*/g, "<em>$1</em>");
    return s.replace(/\u0000(\d+)\u0000/g, (_, n) => spans[Number(n)]);
}

function codeBlock(body, runnable) {
    const match = body.length === 1 ? RUN.exec(body[0].trim()) : null;
    if (match && runnable) {
        return `<div class="run" data-script="${escapeHtml(match[1])}" data-args="${escapeHtml(match[2] || "")}"></div>`;
    }
    return `<pre><code>${escapeHtml(body.join("\n"))}</code></pre>`;
}

function tableBlock(rows) {
    const cells = row => row.trim().replace(/^\|/, "").replace(/\|$/, "").split("|").map(cell => cell.trim());
    const head = cells(rows[0]);
    const body = rows.slice(2).map(cells);
    return "<table><thead><tr>" + head.map(c => `<th>${inline(c)}</th>`).join("") + "</tr></thead><tbody>"
        + body.map(r => "<tr>" + r.map(c => `<td>${inline(c)}</td>`).join("") + "</tr>").join("")
        + "</tbody></table>";
}

const startsBlock = line => /^(```|#{1,4} |\||- |<details>|<!--|!\[)/.test(line);

function blocks(lines, runnable) {
    const out = [];
    let i = 0;
    while (i < lines.length) {
        const line = lines[i];
        let m;
        if (!line.trim() || line.startsWith("<!--")) {
            i++;  // blank lines, and comments meant for whoever edits the lesson
        } else if ((m = /^!\[([^\]]*)\]\(([^)\s]+)\)\s*$/.exec(line))) {
            out.push(`<figure><img src="${escapeHtml(m[2])}" alt="${escapeHtml(m[1])}"></figure>`);
            i++;
        } else if (line.startsWith("```")) {
            const body = [];
            for (i++; i < lines.length && !lines[i].startsWith("```"); i++) body.push(lines[i]);
            i++;
            out.push(codeBlock(body, runnable));
        } else if ((m = /^(#{1,4}) (.*)$/.exec(line))) {
            out.push(`<h${m[1].length}>${inline(m[2])}</h${m[1].length}>`);
            i++;
        } else if ((m = /^<details><summary>(.*)<\/summary>\s*$/.exec(line))) {
            const inner = [];
            for (i++; i < lines.length && lines[i].trim() !== "</details>"; i++) inner.push(lines[i]);
            i++;
            // what is inside an "expected" box is output to read, never a command to run
            out.push(`<details><summary>${inline(m[1])}</summary>${blocks(inner, false)}</details>`);
        } else if (line.startsWith("|")) {
            const rows = [];
            for (; i < lines.length && lines[i].startsWith("|"); i++) rows.push(lines[i]);
            out.push(tableBlock(rows));
        } else if (line.startsWith("- ")) {
            const items = [];
            for (; i < lines.length && (lines[i].startsWith("- ") || /^ {2}\S/.test(lines[i])); i++) {
                if (lines[i].startsWith("- ")) items.push(lines[i].slice(2));
                else items[items.length - 1] += " " + lines[i].trim();
            }
            out.push("<ul>" + items.map(item => `<li>${inline(item)}</li>`).join("") + "</ul>");
        } else {
            const text = [];
            for (; i < lines.length && lines[i].trim() && !startsBlock(lines[i]); i++) text.push(lines[i].trim());
            out.push(`<p>${inline(text.join(" "))}</p>`);
        }
    }
    return out.join("\n");
}

export function render(markdown) {
    return blocks(markdown.replace(/\r/g, "").split("\n"), true);
}
