document.addEventListener("DOMContentLoaded", function () {

    // JavaScript playground
    const runButton = document.getElementById("runCode");
    const editor = document.getElementById("codeEditor");
    const output = document.getElementById("codeOutput");

    if (runButton && editor && output) {
        runButton.addEventListener("click", function () {
            output.textContent = "";

            const code = editor.value;
            const logs = [];

            const safeConsole = {
                log: (...values) => {
                    logs.push(values.map(value => {
                        if (typeof value === "object") {
                            return JSON.stringify(value);
                        }
                        return String(value);
                    }).join(" "));
                }
            };

            try {
                // Runs user-entered JavaScript in a separate browser worker.
                const workerCode = `
                    self.console = {
                        log: (...args) => {
                            self.postMessage({
                                type: "log",
                                values: args.map(x => String(x))
                            });
                        }
                    };

                    try {
                        ${code}
                        self.postMessage({type: "done"});
                    } catch(error) {
                        self.postMessage({
                            type: "error",
                            message: error.message
                        });
                    }
                `;

                const blob = new Blob([workerCode], {
                    type: "application/javascript"
                });

                const workerUrl = URL.createObjectURL(blob);
                const worker = new Worker(workerUrl);

                let finished = false;

                worker.onmessage = function (event) {
                    if (event.data.type === "log") {
                        output.textContent += event.data.values.join(" ") + "\n";
                    }

                    if (event.data.type === "error") {
                        output.textContent += "Error: " + event.data.message;
                    }

                    if (event.data.type === "done" || event.data.type === "error") {
                        finished = true;
                        worker.terminate();
                        URL.revokeObjectURL(workerUrl);
                    }
                };

                worker.onerror = function () {
                    output.textContent += "Unable to execute this example.";
                    worker.terminate();
                    URL.revokeObjectURL(workerUrl);
                };

                setTimeout(function () {
                    if (!finished) {
                        worker.terminate();
                        URL.revokeObjectURL(workerUrl);
                        output.textContent += "\nExecution timed out.";
                    }
                }, 2000);

            } catch (error) {
                output.textContent = "Error: " + error.message;
            }
        });
    }

    // Quiz option selection
    document.querySelectorAll(".quiz-option input").forEach(input => {
        input.addEventListener("change", function () {
            const parent = this.closest(".option-list");
            if (!parent) return;

            parent.querySelectorAll(".quiz-option").forEach(option => {
                option.classList.remove("selected");
            });

            this.closest(".quiz-option").classList.add("selected");
        });
    });

    // Automatically dismiss notifications
    document.querySelectorAll(".flash-message").forEach(message => {
        setTimeout(() => {
            message.style.opacity = "0";
            message.style.transition = "opacity .5s";
            setTimeout(() => message.remove(), 500);
        }, 4000);
    });

});