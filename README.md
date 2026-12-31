# Learning journal starter

A public journal of what you're learning, on your own GitHub account. You learn with Claude, tell it what to write about, and it posts a short entry. The website updates by itself.

The journal is yours. It isn't tied to an employer, and every entry is a plain text file you can take anywhere.

## Set up your journal
You need a personal GitHub account, signed up with your personal email address, and a paid Claude account (your own or a team's).

1. **Copy this repository.** Click **Use this template**, then **Create a new repository**. Name it `learning-journal` and choose **Public**. Don't use Fork, because work in a fork doesn't show on your GitHub activity graph.
2. **Turn on the website.** In your new repository, go to **Settings**, then **Pages**. Under **Source**, choose **GitHub Actions**.
3. **Connect Claude.** Go to [claude.ai/code](https://claude.ai/code), connect your GitHub account, and give Claude access to `learning-journal` only.
4. **Introduce yourself.** Start a session on `learning-journal` and say: *Set up my journal.*

Your journal will be at `https://YOUR-USERNAME.github.io/learning-journal/`. If it isn't there after a few minutes, open the **Actions** tab, choose **Publish**, and click **Run workflow**.

## Each day
1. Start a session on your journal at claude.ai/code, or in the **Code** tab of the Claude phone app.
2. Learn something. Ask questions, and ask Claude to test you.
3. Say what to write about, for example: *Write an entry about how left joins work.*
4. Read the draft. Change anything that is wrong or doesn't sound like you.
5. Say *post it*.

No Claude today? On GitHub, open the `entries` folder, choose **Add file**, and copy the layout of an earlier entry.

## Keep work out of it
Everything here is public, and copies can survive after you delete something. Write about the skill, never about your employer's business: no code, screenshots, customer details, prices or internal problems. Use made-up examples.

An automatic check looks for slips such as passwords, email addresses and phone numbers. It can't recognise confidential information, so **you are the real check**. Read every entry before you say yes.

Claude also compares each draft with [privacy-cues.md](privacy-cues.md), a list of signs that something may be confidential. When you take something out, Claude suggests a new sign for the list, so it improves as you use it. The list is public, so it only ever describes things in general words.

You can also give the check a private list of words to stop, such as an employer's name. Go to **Settings > Secrets and variables > Actions**, and add a secret called `BLOCKED_WORDS` with the words separated by commas. This list is only checked after an entry reaches GitHub, so it keeps a word off the website but not out of the repository's history.

## What's inside
| Where | What |
|---|---|
| `entries/` | Your entries, one file each |
| `journal.toml` | Your name, introduction, colour and links |
| `privacy-cues.md` | Signs of confidential information, which grow over time |
| `CLAUDE.md` | The instructions Claude follows |
| `tools/`, `.github/` | The check, the website builder and the automation |

Anyone is welcome to copy and change this starter.
