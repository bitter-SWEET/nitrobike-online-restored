# Nitrobike (USA) — PS2Online Restored

Turns your own rip of **Nitrobike (USA)** (`SLUS-21738`) into the online-restored version for PS2Online.

> [!NOTE]
> This patch contains **no** game files and **no** Sony code. The PS2 network modules the game needs must be supplied from **your own** copies of other PS2 games ([step 2](#step-2--add-the-network-modules)).

## What's in the patch

- Online mode switched back on in the Multiplayer menu
- Stable joining, hosting and leaving games
- 3–6 player races
- **Max Players** option when creating a game, and a **Game Info** box (<kbd>Square</kbd>)
- 60-second lobby countdown
- Memory fixes for long sessions and full fields
- Proper disconnect screens when leaving online play

## Requirements

- Your **Nitrobike (USA)** ISO
- A PPF patcher: PPF-O-Matic (Windows) or [ROM Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) (browser)
- [Python 3](https://www.python.org/downloads/) for step 2
- ISOs of PS2 games you own that contain the network modules ([see below](#known-sources))
- An MD5 checker (optional, but recommended)

## Checksums

| Stage | MD5 |
|---|---|
| Retail ISO (before patching) | `5aef23c2872a217315b5ed54b28adbbe` |
| After step 1 (PPF applied) | `ef7932073bab81691dabe5bbf938abf0` |
| After step 2 (finished ISO) | `6ecc1159fe6314b70caf53b5ff12ccdf` |

## Step 1 — Apply the PPF

Apply `Nitrobike Online Restored v49.ppf` to your ripped ISO, then check its MD5 against the table above.

## Step 2 — Add the network modules

The retail Nitrobike disc contains no network drivers. The patch makes room for 11 standard Sony network modules, which you must copy from your own discs. Use the included `inject_modules.py` script to inject them:

```sh
python inject_modules.py "Nitrobike (patched).iso" "Other Game 1.iso" "Other Game 2.iso"
```

Each source can be an ISO, a folder of extracted files, or individual `.IRX` files. The script finds the modules by checksum, so only exact copies are used. If any are missing, it lists them, and you can run it again with more sources. It refuses to run on an ISO that hasn't been patched in step 1.

### Known sources

USA versions:

| Game | Serial | Modules |
|---|---|---|
| World Series of Poker: Tournament of Champions | `SLUS-21491` | All 11 (this patch was tested against it) |

Other games may also work, as long as the checksums match.

<details>
<summary>Adding the modules by hand</summary>

Write each file into the patched ISO at byte offset **LBA × 2048**.

| File | LBA | Size (bytes) | MD5 |
|---|---:|---:|---|
| `DEV9.IRX` | 1599000 | 14309 | `a82b49e52e90aeef756f3f2f1db48aca` |
| `EZNETCNF.IRX` | 1599007 | 8157 | `b5a2b4e277d74b6251d6f00d154cf9c2` |
| `EZNETCTL.IRX` | 1599011 | 12293 | `499ce4bbfb9e9ef40ab79343b079bfd1` |
| `INET.IRX` | 1599018 | 143677 | `e2f6ef99f3b86dd270d03f661452ac67` |
| `INETCTL.IRX` | 1599089 | 24861 | `34484377b5abdaa753040c0a711364e3` |
| `LIBNET.IRX` | 1599102 | 6693 | `ba522bb7d8d80268ab590e474ad3f8e0` |
| `MSIFRPC.IRX` | 1599106 | 8105 | `c396795711f3484d78789aa07f64bb60` |
| `NETCNF.IRX` | 1599110 | 66253 | `2c56f50bbd868ed67c09d73339470cad` |
| `PPP.IRX` | 1599143 | 102589 | `b3d319acddb66890050c00cdcf9776bb` |
| `PPPOE.IRX` | 1599194 | 17305 | `a8a7f808971cc37569ae6d97feb92ec1` |
| `SMAP.IRX` | 1599203 | 17089 | `3be9d2678eeeda31ae7fdbaaf8aae612` |

</details>

## Playing online

- **DNS:** `45.7.228.197` (in the PS2 network settings, or in PCSX2)
- **Everyone in a lobby must be on the same patch version.** Older builds disagree about the countdown and player-status messages.

### PCSX2

> [!IMPORTANT]
> Emulation speed must be **100%**. Faster speeds break the online timeouts.

On Windows, turn off receive offload, or incoming packets get dropped as "jumbo frames" and joining fails. Run these in an **admin** Command Prompt or Windows PowerShell, then reboot:

```bat
netsh int udp set global uro=disabled
netsh int tcp set global rsc=disabled
```

Check with `netsh int udp show global`, which should show **Receive Offload State: disabled**.

## Known issues

- Account creation does not work and needs further investigation.
- Features that rely on accounts, such as leaderboards, also do not work.
- Going from an online race to Career mode and then to an Exhibition race may run out of memory.
- Not every track has been thoroughly tested.

## Special thanks

- xCrISTiAhNx and Ramiro of https://ps2online.com/ for enabling OpenSpy support and testing
- [littlejug7964](https://github.com/littlejug7964) and Demon27248 for inspiring this project and testing
- [chc](https://github.com/chc), [NicknineTheEagle](https://github.com/NicknineTheEagle), and [senneschall](https://github.com/senneschall) for their work on OpenSpy


## Disclaimer

This is an unofficial fan project, not affiliated with or endorsed by the game's publisher or developer, Sony, or GameSpy. You must supply your own legally obtained copy of the game.
