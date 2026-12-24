# Automatic scripts

| Script | What it does | When it runs |
| --- | --- | --- |
| `check_atlas.py` | Structure, no lost rules, compatibility (Hard Rule 3), tool families | Every change (GitHub checks) |
| `build_pages.py` | Rebuilds the readable tables and the health page; checks links | Every change (GitHub checks) |
| `notion_map.py` | Rebuilds the read-only Notion map: every page as hierarchy trees, from this GitHub version | Every change to main (workflow "Update the Notion map") |

## Notion map: one-time setup (Kurt)

The map updates itself within about a minute of every change, once GitHub has a Notion key:

1. Open **notion.so/profile/integrations** (or Settings → Connections → Develop or manage integrations) and click **New integration**. Name it `Atlas Archon map`, pick your workspace, type **Internal**, and save. Copy the **Internal Integration Secret**.
2. In Notion, open the **ATLAS ARCHON** page → **•••** (top right) → **Connections** → add **Atlas Archon map**.
3. In GitHub, open the repository → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**. Name: `NOTION_TOKEN`. Paste the secret. Save.

Never paste the secret into a chat. Until step 3 is done, the job says "Notion map skipped" and changes nothing.

The map only writes inside the ATLAS ARCHON page. It never deletes a page or database; it only replaces the text of the map pages it owns. Optional: the repository variable `NOTION_MAP_ROOT` can point it at a different root page.
