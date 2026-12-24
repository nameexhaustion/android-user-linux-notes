# For AI agents

This repository is a knowledge base: one Markdown page per fault. *xp* is the Android app, described in the
[README](README.md), that most findings come from. Its source isn't here.

## Find a page

1. Search by the error text, function, device or symptom. Every word must match:

   ```sh
   python3 catalog/catalog.py --search "zink mali"    # needs Python 3 and PyYAML
   grep -rniE 'VK_ERROR_DEVICE_LOST|device lost' --include='*.md' android graphics hardware linux devices
   ```

2. Nothing found? Read [catalog/pages.md](catalog/pages.md): every page on one line, with its devices, status and evidence date.
3. Starting from something else:
   - a device: `devices/<maker>/<maker>-<model>.md` lists its own faults and those elsewhere that affect it;
   - a project such as Mesa or FEX: `projects/<project>.md` lists its faults and what xp's patches change;
   - an area: the `README.md` in each folder lists its pages by symptom, with the fix.

Don't load `catalog/v1.json`, `catalog/by-topic.md` or `catalog/by-source.md` whole: they are large and repeat the pages. Query
`v1.json` with `jq` instead.

## Read a page

- The frontmatter gives `devices`, `component` and `status`. The first bullets give the symptom, cause and fix. Read further only
  if they match your case.
- **Fix** is for the developer of the app or library. **Workarounds for users** is what someone can do without changing code.
  Write it as an instruction ("use the Turnip driver instead"): a bare name reads as if those users were affected.
- `status` says how far the finding got: `observed` (a fix may be untested), `reproduced`, `timing-tested`,
  `workaround-tested`, `fixed-upstream`.
- **Tested on** says what wasn't tested. Don't extend a finding to another device, driver or version without checking it there.
- Versions and upstream states were true on the evidence date in `catalog/pages.md`. Check them again before you rely on them.

## Where a page belongs

A page lives in the first folder that fits. Other folders link to it.

| What is at fault | Folder |
|---|---|
| One maker's system, firmware or hardware, or a cause unknown and seen on that maker's devices only | `devices/<maker>/` |
| A GPU driver, Mesa, or a chip's video codec | `graphics/` |
| Speed, heat, battery, or the refresh rate of a screen | `hardware/` |
| A Linux program, library or the kernel | `linux/` |
| Android itself, or how an app uses it | `android/` |

## Change something

- One fault per page. Its title is what someone would search for. Copy the shape of a neighbouring page.
- Each page needs `catalog/entries/fNNN.yaml`. Then run `python3 catalog/catalog.py`, and check with `python3 catalog/catalog.py --check`
  and `python3 catalog/test_catalog.py`.
- `patches/` is copied from xp by a script. Don't edit it: describe the change you want in an issue.
- In the entry, `aliases` holds what else someone would search for: error codes, function names, other words for the symptom.
- Generated, don't edit: `catalog/v1.json`, `catalog/pages.md`, `catalog/by-topic.md`, `catalog/by-source.md`, and the lines that end
  a page: "Patches from xp" links the patches whose series file names the page, and "Also searched as" holds the aliases its text lacks.
- Before you call a patch or fix one for upstream, look for the commit that caused the behaviour. If the project chose it on purpose
  (a new requirement, removed code, a documented option), don't suggest undoing it there. Put the fix where it belongs, such as the
  driver, and describe the patch as one to carry.
- A page about a project that xp patches opens with that project's own rule on AI-written code, with a link. Check the rule before
  you publish a patch file: where the project accepts no such code, describe the fault and leave the patch out.
- A fault that could be misused gets no page. Name the component and the effect in a few words in its folder's index or on the
  device's page, under "Also known", never the trigger, the cause or a workaround. Don't describe it anywhere else.
- State only what was seen, and on which device. Leave out serial numbers, addresses, account names and personal content.
