// Colours for the Python of the lessons, one HTML string per line, and which
// lines are the new piece of the lesson. It knows only what lesson.py files use.

const TOKEN = new RegExp([
    /(?<comment>#[^\n]*)/,
    /(?<string>[rbfRBF]{0,2}(?:"""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))/,
    /(?<number>\b\d[\d_]*(?:\.\d+)?(?:e[+-]?\d+)?\b)/,
    /(?<name>[A-Za-z_]\w*)/,
].map(part => part.source).join("|"), "g");

const KEYWORDS = new Set(("False None True and as assert break class continue def del elif else except finally for from global if "
    + "import in is lambda nonlocal not or pass raise return try while with yield").split(" "));

const escape = text => text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

export function highlight(source) {
    let html = "", last = 0, previous = "";
    const paint = (kind, text) => // a token can span several lines: close and reopen it at each one
        text.split("\n").map(part => part && `<span class="py-${kind}">${escape(part)}</span>`).join("\n");
    for (const match of source.matchAll(TOKEN)) {
        const text = match[0];
        html += escape(source.slice(last, match.index));
        last = match.index + text.length;
        const { comment, string, number } = match.groups;
        if (comment) html += paint("comment", text);
        else if (string) html += paint("string", text);
        else if (number) html += paint("number", text);
        else if (KEYWORDS.has(text)) html += paint("keyword", text);
        else if (previous === "def" || previous === "class") html += paint("def", text);
        else html += escape(text);
        previous = text;
    }
    return (html + escape(source.slice(last))).replace(/\n$/, "").split("\n");
}

// The piece between "# --- new in this lesson" (or "changed") and what comes after it:
// the next "# ---" title, or the functions that only read the values and print.
export function newLines(source) {
    const lines = source.split("\n");
    const start = lines.findIndex(line => /^# --- (new|changed) in this lesson/.test(line));
    if (start < 0) return null;
    let end = lines.findIndex((line, n) => n > start && /^(# --- |def (positive_\w+|whole_number|hidden_number|show_one_example|main)\b)/.test(line));
    if (end < 0) end = lines.length;
    while (!lines[end - 1].trim()) end--;
    return [start + 1, end];   // counted from 1, both included
}
