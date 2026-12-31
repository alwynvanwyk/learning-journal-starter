# Learning journal starter

A public journal of what you're learning, on your own GitHub account. You learn with Claude, tell it what to write about, and it posts a short entry. The website updates by itself.

The journal is yours. It isn't tied to an employer, and every entry is a plain text file you can take anywhere.

## Set up your journal
This takes about 20 minutes, and you only do it once. A laptop is easier than a phone for this part. You don't need to write any code.

### Before you start
- **A GitHub account of your own**, signed up with your personal email address. Create one at [github.com/signup](https://github.com/signup).
- **A Claude account that includes Claude Code.** That is a Pro or Max plan, or a seat on a Team plan. On a Team plan, an owner must first turn on GitHub under [Organization settings > Connectors](https://claude.ai/admin-settings/connectors).

### 1. Make your own copy
1. Sign in to GitHub and open [the starter](https://github.com/alwynvanwyk/learning-journal-starter).
2. Click the green **Use this template** button, then **Create a new repository**.
3. Under **Owner**, choose yourself. For the name, type `learning-journal`.
4. Choose **Public**, then click **Create repository**.

Don't use **Fork**. Work in a fork doesn't show on your GitHub activity graph.

### 2. Turn on your website
1. In your new `learning-journal` repository, click **Settings** in the top row. If you can't see it, look under **...**.
2. Click **Pages** in the menu on the left.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**. It saves by itself.

### 3. Connect Claude to GitHub
1. Open [claude.ai/code](https://claude.ai/code) and sign in to Claude.
2. When it asks you to connect GitHub, continue and approve.
3. When it asks you to install the Claude GitHub App, choose **Only select repositories**, pick `learning-journal`, and install.
4. If you see **Create your first cloud environment**, leave everything as it is and click **Create & finish**.

### 4. Let Claude finish the setup
1. At claude.ai/code, use the repository selector near the message box to choose `learning-journal`.
2. Type **Set up my journal** and send it.
3. Claude asks for the name to show, a sentence about what you're learning, and a colour. Answer in the chat.
4. Wait about two minutes, then open `https://YOUR-USERNAME.github.io/learning-journal/`, with your GitHub username in place of `YOUR-USERNAME`.

You should see your name at the top and a sample entry. Your first real entry replaces the sample.

### If something goes wrong
| What you see | What to do |
|---|---|
| "404" at your web address | Check step 2. Then open the **Actions** tab in your repository, click **Publish**, and click **Run workflow**. |
| No GitHub sign-in button on claude.ai/code | On a Team plan, ask the owner to turn on the GitHub connector. Then reload the page. |
| "Claude Code isn't available on your account" | Ask your Team plan's owner for a seat that includes Claude Code. |
| `learning-journal` isn't in the list | [Check the Claude GitHub App](https://github.com/apps/claude/installations/new) and give it access to `learning-journal`. |
| Something else | Copy the message or take a screenshot, and ask Claude in the same session. |

## Each day
1. Open claude.ai/code, or the **Code** tab in the Claude phone app, and choose `learning-journal`.
2. Learn something. Ask questions, and ask Claude to test you.
3. Say what to write about, for example: *Write an entry about how left joins work.*
4. Read the draft. Change anything that is wrong or doesn't sound like you.
5. Say *post it*. It appears on your website in a minute or two.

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
