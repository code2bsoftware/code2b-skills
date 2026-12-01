// Handles vscode://code2b.code2b-visualize-opener/open?url=<loopback URL>.
// Only opens http://127.0.0.1 or http://localhost pages; everything else is refused.
const vscode = require("vscode");

exports.activate = (context) => {
  context.subscriptions.push(vscode.window.registerUriHandler({
    async handleUri(uri) {
      let target;
      try {
        target = new URL(new URLSearchParams(uri.query).get("url") || "");
      } catch {
        target = null;
      }
      const loopback = target && target.protocol === "http:" && ["127.0.0.1", "localhost"].includes(target.hostname);
      if (uri.path !== "/open" || !loopback) {
        vscode.window.showErrorMessage("code2b-visualize: refused to open a non-local review URL.");
        return;
      }
      await vscode.commands.executeCommand("simpleBrowser.api.open", vscode.Uri.parse(target.toString()), {
        viewColumn: vscode.ViewColumn.Active,
        preserveFocus: false,
      });
    },
  }));
};

exports.deactivate = () => {};
