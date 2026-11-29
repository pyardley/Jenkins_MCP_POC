# Mac setup

Get this repo running on a Mac. You need Docker Desktop. You do not need Jenkins, Python, or Ruby installed on the Mac.

Run every command from the repo folder.

## 1. Install Docker Desktop

Install [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/) and open it. Wait until it says the engine is running.

## 2. Clone the repo

```bash
git clone https://github.com/pyardley/Jenkins_MCP_POC.git
cd Jenkins_MCP_POC
```

## 3. Create the local env file

```bash
cp .env.example .env
```

Leave the values as they are. They are passwords for this disposable Jenkins only.

Sign-in for the Jenkins page is user `admin`, password `admin-local-only`.

## 4. Start Jenkins

```bash
docker compose up
```

Leave this terminal open. The first start downloads images and can take several minutes.

Wait until the log shows Jenkins is healthy. Then open:

```text
http://127.0.0.1:8080
```

If that page does not load, port 8080 is already in use. Stop Compose with Ctrl+C, set `JENKINS_HTTP_PORT=18080` in `.env`, start Compose again, and open `http://127.0.0.1:18080`.

## 5. Seed the six builds

Open a second terminal in the same folder.

```bash
docker compose run --rm seed
```

Wait until it prints six lines, one per `FAILURE_MODE`, each with a build number and `SUCCESS` or `FAILURE`. Those numbers are the ones to ask about in chat. They are also written to `eval/seeded-builds.txt`.

Saved examples of the archived summary for each mode are in `examples/build-summaries/`.

## 6. Connect Claude in VS Code

Claude does not see the Cursor skill or `.cursor/mcp.json`. From the repo folder, with Jenkins still healthy:

```bash
mkdir -p .claude/skills
ln -s ../../.cursor/skills/jenkins-failure-bundle .claude/skills/jenkins-failure-bundle
```

Create `.mcp.json` in the repo folder:

```json
{
  "mcpServers": {
    "jenkins": {
      "type": "stdio",
      "command": "docker",
      "args": ["compose", "run", "--rm", "-T", "mcp"]
    },
    "jenkins-parts": {
      "type": "stdio",
      "command": "docker",
      "args": ["compose", "run", "--rm", "-T", "mcp-parts"]
    }
  }
}
```

`jenkins` is the failure bundle. `jenkins-parts` is `list_recent_builds`, `get_build`, `get_test_report`, and `get_console_tail`. It does not include `get_failure_bundle`. Approve both servers in `/mcp`. The `jenkins-from-tools` skill uses `jenkins-parts` and answers in the same form as `jenkins-failure-bundle`.

Open this folder in VS Code and start Claude Code.

1. Accept the trust prompt for the folder.
2. In chat, run `/mcp` and approve `jenkins` and `jenkins-parts`.
3. Start a new chat.
4. Run `/skills` and check that `jenkins-failure-bundle` is listed.

Ask with the build number from step 5:

```text
Use the jenkins-failure-bundle skill.
Did build N succeed? If not, what failed?
What should I change to make it pass?
Which commit or parameter is involved?
```

The first answer waits while the MCP container starts. Expand the `get_failure_bundle` tool result to see the same text as `build-summary.txt`.

## 7. Stop it

In the terminal where Compose is running, press Ctrl+C.

Start again later with `docker compose up` from this folder. The seeded builds are still there. Do not run `docker compose down -v` unless you mean to delete them and the API tokens.
