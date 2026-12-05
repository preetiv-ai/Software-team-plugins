# Professional Delivery Team plugin marketplace

Six designation plugins, 60 professional role skills and six coordination skills. No organization-specific context, required external APIs or MCP servers. The repository name is a working label; plugin behavior is organization-neutral.

| Plugin | Professional roles | Coordination |
|---|---:|---:|
| 01-pm | 7 | 1 |
| 02-sa | 9 | 1 |
| 03-ux | 9 | 1 |
| 04-dev | 11 | 1 |
| 05-qa | 13 | 1 |
| 06-ops | 11 | 1 |

## Setup
1. Create a dedicated private GitHub repository and push this source after review. Do not mix with application code or operational data.
2. In eligible ChatGPT workspaces, Admin Console > Plugins > Add > Import marketplace; enter repository URL, leave path empty, select branch main. Review import results and installation policies. Alternatively use the repo marketplace in ChatGPT desktop/Codex.
3. Provide your own project context using `shared/project-context-template.md`. Use the appropriate role or coordination skill. Review each version before downstream handover.
4. Install development dependencies with `python -m pip install -r requirements-dev.txt`. Validate with `python scripts/validate.py`; build individual plugin archives using `python scripts/package.py`. Use semantic versions and tags such as `01-pm-v1.1.0`. The existing live 01-PM was not updated.

References: https://developers.openai.com/plugins/build/plugins and https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github . Local structural validation is not a live import or runtime test.
