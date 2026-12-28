# How to change the rules

Open a pull request with one change and say which mistake it prevents, with an example from a real text if you have one. The owner decides what goes into `main`.

## Before you write

- Look for a rule that already covers the case, and sharpen it instead of adding a second one. Each rule is written once.
- Keep the rules universal. A fact about one site, service or AI model belongs in a project card.
- Put evidence and its links in [Evidence and sources](rules/SOURCES.md), and say what the source can't prove.
- Don't add personal data, client texts or anything you have no right to share. Deleted files stay in the Git history. Your change is published under the same [licenses](README.md#license).

Change the rules in `rules/`, not in the skills. A skill only says which rules to open and in what order.

## Before you open the pull request

1. Run the tests from the root of the repository:

   ```sh
   python3 -m unittest discover -s tools
   ```

2. If you changed a skill or the plugin files, run `claude plugin validate .`.
3. Check the links you touched, headings included: other files link to them.
4. Raise the version in `.claude-plugin/plugin.json` and add a line to the [changelog](CHANGELOG.md). Installed copies get the change only with a new version.

If you change what a rule requires, raise the version of the rules as well: in the README and in the headings of `rules/`.
