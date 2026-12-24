---
component: Ubuntu's systemd-resolved package in a container, chroot or Android app
status: workaround-tested
---

# Name lookups fail after `apt install systemd` in a container or chroot: systemd-resolved takes over `/etc/resolv.conf`

Ubuntu 26.04

- **Symptom:** after a package brought in systemd, programs can't find any host ("Temporary failure in name
  resolution").
- **Cause:** Ubuntu's `systemd` recommends `systemd-resolved`. Its installation replaces `/etc/resolv.conf` with a link
  into `/run/systemd/resolve`, which its service is supposed to fill. Where systemd doesn't run, nothing does.
- **Fix:** none needed in systemd: the package expects its service to run.
  - **Workarounds for users:** remove `systemd-resolved` and write `/etc/resolv.conf` again.

## What to do

**To repair it:**

```sh
sudo rm /etc/resolv.conf
echo 'nameserver 1.1.1.1' | sudo tee /etc/resolv.conf
sudo apt remove systemd-resolved
```

The first two lines come first because `apt` may need the network. If the package left a copy of your old file, it is
`/etc/.resolv.conf.systemd-resolved.bak`.

**To prevent it,** forbid the package:

```sh
sudo tee /etc/apt/preferences.d/no-resolved <<'EOF'
Package: systemd-resolved
Pin: release *
Pin-Priority: -1
EOF
```

Or install systemd without the packages it recommends: `sudo apt install --no-install-recommends systemd`.

Keep systemd-resolved where systemd runs as the first process and starts it.

## How to check

```sh
readlink /etc/resolv.conf      # ../run/systemd/resolve/stub-resolv.conf
cat /etc/resolv.conf           # No such file or directory
```

## Details

Debian's version of the install script first copies the old file to the link's new target. Lookups can then go on
working until `/run` is emptied, such as at the next start of the container. Debian's `systemd` only suggests
`systemd-resolved`, so there it isn't installed by itself.

## Tested on

- Ubuntu 26.04 with systemd 259, 11 November 2026: the package was installed in a `chroot`, and the link was there
  afterwards. xp installs systemd without recommended packages and blocks this one.
- The repair steps weren't tried as written.

## References

- Debian:
  [`systemd-resolved.postinst`](https://salsa.debian.org/systemd-team/systemd/-/blob/debian/master/debian/systemd-resolved.postinst),
  read on 23 December 2026. Ubuntu's copy wasn't compared.

## See also

[No internet after a change of Wi-Fi](no-dns-after-changing-wifi-resolv-conf.md): the file is there, but names an old
server.

**Also searched as:** no DNS after apt install
