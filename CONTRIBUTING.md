# How to change the rules

Open a pull request with one change and say which mistake it prevents. A new or changed rule must first be [tried on a live project](#tried-on-a-live-project). The owner decides what goes into `main`.

A project that uses these rules can also [send its improvements automatically](#automatic-contributions).

## Tried on a live project

A rule can sound right and still get in the way of real work. So a new or changed rule is accepted for review only when all of this is true:

1. It was used on at least one page that is published and open to readers. Trial texts and invented examples don't count.
2. The page passed the [quality gate](rules/QUALITY-GATE.md) with the change, and the live page was checked after publication.
3. You can show the same place before and after, and name the mistake the change prevents.
4. You say where the change didn't help or didn't fit.

One page is enough to propose a rule, not to prove that it brings traffic. If you claim an effect on visits, sign-ups or citations, attach a [measurement](rules/MEASUREMENT.md). Otherwise write "effect not measured".

A broken link, a typo, an outdated fact or a mistake in a script needs no trial. Show the source or the way to repeat the mistake.

## Automatic contributions

The AI model that writes for your project notices where a rule fails, tries a fix on your pages and sends it here once it has worked. The project owner chooses how far this goes in the "Contributions" field of the [project card](rules/CORE.md#step-0-project-card):

| Value | What the model does |
|---|---|
| `off` | Keeps no log, sends nothing and doesn't offer to |
| `ask` | Names the gap and asks before it starts a log or a trial. Later shows the exact text of the contribution and sends it after a yes. This is the default |
| `auto` | Keeps the log, runs the trial and sends the contribution without asking once the trial is complete. Then gives the owner the link |

Only the owner sets `auto`, because a pull request here is public. The model never changes this value itself.

**1. Note.** When a rule is missing, unclear or leads to a worse text, add a row to `rules-log.md` in your own project. The log stays there.

| Date | Rule | What went wrong | Change tried | Page | Result | Status |
|---|---|---|---|---|---|---|
| [date] | [file and heading] | [the mistake] | [new wording] | [address] | [what happened, where it didn't fit] | noted, on trial, tried, sent or dropped |

**2. Try.** Use the change on the next suitable page. While the trial lasts, it applies only in your project. It can't weaken the [main rules](rules/CORE.md#main-rules) or skip a question of the quality gate. When all the conditions above are met, set the status to "tried".

**3. Prepare.** Look through the current rules and the open and closed pull requests and issues. If the change is already there, add nothing. Reword it so that it works for any site.

**4. Clean.** Remove client names, personal data, unpublished texts, figures from analytics and internal links. Name your page only if the owner allows it; otherwise write "page address withheld" and describe the type of page. Check the name and email in your commits too, because they become public. If the email is private, commit with your GitHub noreply address.

**5. Send.** One change makes one pull request from your fork, with the template filled in and the checks below passed. If you can't make a fork, open an issue with the same fields. Record the link in the log and set the status to "sent".

Nothing is merged automatically. The owner of the rules reads each proposal, and an answer may be no. If it is, record the reason in the log and don't send the same change again.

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
4. Leave the version alone: the owner raises it at release. Two proposals that both claim the next number would conflict.

## At release

The owner raises the version in `.claude-plugin/plugin.json` and adds a line to the [changelog](CHANGELOG.md). Installed copies get the change only with a new version. If the change affects what a rule requires, the version of the rules goes up as well: in the README and in the headings of `rules/`.
