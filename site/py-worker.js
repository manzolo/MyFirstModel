// Runs a lesson file with Python inside the browser (Pyodide), off the main
// thread so the page never freezes and a long run can be stopped.
// The lesson is the very same lesson.py the terminal runs: main(argv) is called
// with the arguments typed in the page.

// A module worker: this Pyodide release is loaded with "import", not importScripts.
import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";

const RUNNER = `
import json, sys

def run_lesson(source, argv_json):
    sys.argv = ["lesson.py"]
    scope = {"__name__": "lesson"}
    exec(compile(source, "lesson.py", "exec"), scope)
    try:
        scope["main"](json.loads(argv_json))
    except SystemExit:
        pass
    sys.stdout.flush()
    sys.stderr.flush()
`;

const python = (async () => {
    const py = await loadPyodide();
    py.runPython(RUNNER);
    return py;
})();

python.then(
    () => postMessage({ type: "ready" }),
    error => postMessage({ type: "failed", text: String(error) }),
);

onmessage = async event => {
    const { id, source, args } = event.data;
    const say = text => postMessage({ id, type: "out", text: text + "\n" });
    try {
        const py = await python;
        py.setStdout({ batched: say });
        py.setStderr({ batched: say });
        py.globals.get("run_lesson")(source, JSON.stringify(args));
    } catch (error) {
        say(String(error));
    }
    postMessage({ id, type: "done" });
};
