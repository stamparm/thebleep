# Where it works

Each row is one machine, one shell. The broken command in each
column was typed into that shell by `ci/compat_matrix.py`, what the
shell printed was handed to the correction engine, and the first
suggestion is what the cell says. Nothing suggested was run.

Rows marked *ci* were recorded by the monthly
[compatibility workflow](../../.github/workflows/compat-matrix.yml)
on a fresh runner, container or virtual machine; rows marked *hand*
by a person running the same script on a machine CI cannot reach.

## Debian 13

`debian-13` · bash 5.2.37(1)-release · Python 3.13.5 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 34 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Debian 13 (elvish)

`debian-13-elvish` · elvish 0.21.0+Debian-2+b7 · Python 3.13.5 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 37 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh; ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Debian 13 (ksh93)

`debian-13-ksh93` · ksh93 93u+m/1.0.10 · Python 3.13.5 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 58 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Debian 13 (mksh)

`debian-13-mksh` · mksh 59 · Python 3.13.5 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 50 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Debian 13 (xonsh)

`debian-13-xonsh` · xonsh 0.19.4 · Python 3.13.5 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 44 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Ubuntu 24.04.5 LTS

`ubuntu-24.04` · bash 5.2.21(1)-release · Python 3.12.3 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 56 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Ubuntu 24.04.4 LTS · by hand

`ubuntu-desktop` · bash 5.2.21(1)-release · Python 3.12.3 · The Bleep 4.0.4 · recorded 2026-09-03 by hand from checkout

Command-only correction in 45 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` | `docker pss` | ✅ `docker ps` |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` | `cargo biuld` | ✅ `cargo build` |

## Ubuntu 26.04.1 LTS · GitHub runner

`ubuntu-runner` · bash 5.3.9(1)-release · Python 3.12.16 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 69 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` | `docker pss` | ✅ `docker ps` |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo has no toolchain here |

## Ubuntu 24.04.4 LTS on WSL 2

`ubuntu-wsl` · bash 5.2.21(1)-release · Python 3.12.3 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 1911 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apt isntall vim` | ✅ `apt install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo is not installed |

## Fedora Linux 45

`fedora` · bash 5.3.15(1)-release · Python 3.15.2 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 40 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `dnf isntall vim` | ✅ `dnf install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## AlmaLinux 9.9

`almalinux-9` · bash 5.1.8(1)-release · Python 3.9.25 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 65 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `dnf isntall vim` | ✅ `dnf install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Arch Linux

`arch` · bash 5.3.20(1)-release · Python 3.14.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 81 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `pacman -s vim` | ✅ `pacman -S vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## openSUSE Tumbleweed

`opensuse-tumbleweed` · bash 5.3.20(1)-release · Python 3.13.18 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 46 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `zypper isntall vim` | ✅ `zypper install vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Alpine Linux v3.24 (sh)

`alpine` · sh sh · Python 3.14.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 79 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `apk isntall vim` | ✅ `apk add vim` |
| needs `sudo` | `cat /etc/shadow` | ✅ `sudo cat /etc/shadow` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## Void Linux

`void` · bash 5.3.0(1)-release · Python 3.14.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 69 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `xbps-instal -S vim` | ✅ `xbps-install -S vim` |
| needs `sudo` | `cat /etc/sudoers` | ✅ `sudo cat /etc/sudoers` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## FreeBSD 14.3-RELEASE (sh)

`freebsd` · sh sh · Python 3.12.14 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 65 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `pkg isntall vim` | ✅ `pkg install vim` |
| needs `sudo` | `cat /etc/master.passwd` | ✅ `sudo cat /etc/master.passwd` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## OpenBSD 7.9

`openbsd` · ksh 5.2.14 · Python 3.13.14 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 290 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `pkg_ad vim` | ✅ `pkg_add vim` |
| needs `sudo` | `cat /etc/master.passwd` | ✅ `doas cat /etc/master.passwd` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## NetBSD 11.0

`netbsd` · bash 5.3.15(1)-release · Python 3.12.14 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 120 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `pkg_ad vim` | ✅ `pkg_add vim` |
| needs `sudo` | `cat /etc/master.passwd` | ✅ `sudo cat /etc/master.passwd` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` |  | ➖ npm is not installed |
| `cargo biuld` |  | ➖ cargo is not installed |

## macOS 26.7.2

`macos-arm64` · zsh 5.9 · Python 3.12.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 99 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `brew isntall wget` | ✅ `brew install wget` |
| needs `sudo` | `cat /etc/master.passwd` | ✅ `sudo cat /etc/master.passwd` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` | `cargo biuld` | ✅ `cargo build` |

## macOS 15.7.9

`macos-intel` · zsh 5.9 · Python 3.12.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 313 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `brew isntall wget` | ✅ `brew install wget` |
| needs `sudo` | `cat /etc/master.passwd` | ✅ `sudo cat /etc/master.passwd` |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x | `./script.sh` | ✅ `chmod +x script.sh && ./script.sh` |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `~/.local/bin/hellotool` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` |  | ➖ docker is not installed |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo has no toolchain here |

## Windows Server 2025 (Git Bash)

`windows-git-bash` · bash 5.3.15(2)-release · Python 3.12.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 111 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `sl -la` | ✅ `ls -la` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `winget isntall vim` | ✅ `winget install vim` |
| needs `sudo` |  | ➖ neither sudo nor doas is installed |
| `mkdir a/b/c` | `mkdir a/b/c` | ✅ `mkdir -p a/b/c` |
| `./script.sh` without +x |  | ➖ no execute bit on Windows |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory | `rm emptydir` | ✅ `rm -r emptydir` |
| installed, not on PATH | `hellotool` | ✅ `'/c/Users/RUNNER~1/AppData/Local/Temp/thebleep-compat-qaa_bxt2/home/.local/bin/hellotool'` |
| `cd..` | `cd..` | ✅ `cd ..` |
| `docker pss` | `docker pss` | ✅ `docker ps` |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo has no toolchain here |

## Windows Server 2025 (PowerShell 5.1)

`windows-powershell` · powershell 5.1.26100.33822 · Python 3.12.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 174 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `lss` | ✅ `ls` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `winget isntall vim` | ✅ `winget install vim` |
| needs `sudo` |  | ➖ no sudo on Windows |
| `mkdir a/b/c` |  | ➖ PowerShell mkdir creates parents by itself |
| `./script.sh` without +x |  | ➖ no execute bit on Windows |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory |  | ➖ PowerShell asks about a directory instead |
| installed, not on PATH | `hellotool` | ✅ `'~\.local\bin\hellotool.cmd'` |
| `cd..` |  | ➖ PowerShell accepts `cd..` as it is |
| `docker pss` | `docker pss` | ✅ `docker ps` |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo has no toolchain here |

## Windows Server 2025 (PowerShell 7.6)

`windows-pwsh` · pwsh 7.6.10 · Python 3.12.10 · The Bleep 4.0.7 · recorded 2026-12-02 by ci from checkout

Command-only correction in 138 ms, median of 5 runs, Python start included.

| slip | typed | answer |
|---|---|---|
| `gti status` | `gti status` | ✅ `git status` |
| `git psuh` | `git psuh` | ✅ `git push` |
| `sl -la` | `lss` | ✅ `ls` |
| `git status --shrot` | `git status --shrot` | ✅ `git status --short` |
| `apt isntall`, `dnf`, `apk`… | `winget isntall vim` | ✅ `winget install vim` |
| needs `sudo` |  | ➖ no sudo on Windows |
| `mkdir a/b/c` |  | ➖ PowerShell mkdir creates parents by itself |
| `./script.sh` without +x |  | ➖ no execute bit on Windows |
| `cd Documnets` | `cd Documnets` | ✅ `cd Documents` |
| `rm` a directory |  | ➖ PowerShell asks about a directory instead |
| installed, not on PATH | `hellotool` | ✅ `'~\.local\bin\hellotool.cmd'` |
| `cd..` |  | ➖ PowerShell accepts `cd..` as it is |
| `docker pss` | `docker pss` | ✅ `docker ps` |
| `npm run bulid` | `npm run bulid` | ✅ `npm run build` |
| `cargo biuld` |  | ➖ cargo has no toolchain here |
