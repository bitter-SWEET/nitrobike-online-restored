Nitrobike (USA) - PS2Online Restored v49
=========================================

Turns your own rip of Nitrobike (USA) (SLUS-21738) into the online-
restored version. The patch contains NO game files and NO Sony code. The
PS2 network modules the game needs must be supplied from your own copies of other
PS2 games, as described in step 2.

WHAT YOU NEED
- Your Nitrobike (USA) ISO. MD5 before patching:
    5aef23c2872a217315b5ed54b28adbbe
- A PPF patcher: PPF-O-Matic (Windows) or ROM Patcher JS (in a browser)
- Python 3 (python.org) for step 2
- ISOs of PS2 games you own that contain the network modules (see step 2)
- MD5 checker (Optional, but recommended)

STEP 1 - APPLY THE PPF
Apply the "Nitrobike Online Restored v49.ppf" patch to your ripped ISO.
MD5 after this step:
    ef7932073bab81691dabe5bbf938abf0

STEP 2 - ADD THE NETWORK MODULES
The retail Nitrobike disc contains no network drivers. The patch makes room for
11 standard Sony network modules, which you must copy from your own discs. Use the
included inject_modules.py script to inject the necessary modules as such:

    python inject_modules.py "Nitrobike (patched).iso" "Other Game 1.iso" "Other Game 2.iso"

Each source can be an ISO, a folder of extracted files, or single .IRX
files. The script finds the modules by checksum, so only exact copies are
used. If any are missing, it lists them, and you can run it again with more
sources.

Known sources (USA versions):
World Series of Poker: Tournament of Champions (SLUS-21491) contains all the necessary
network modules and what this patch was tested against

MD5 after this step (finished ISO):
    6ecc1159fe6314b70caf53b5ff12ccdf

Adding the modules by hand: write each file at byte offset LBA x 2048.
    File           LBA       Size    MD5
    DEV9.IRX       1599000   14309   a82b49e52e90aeef756f3f2f1db48aca
    EZNETCNF.IRX   1599007    8157   b5a2b4e277d74b6251d6f00d154cf9c2
    EZNETCTL.IRX   1599011   12293   499ce4bbfb9e9ef40ab79343b079bfd1
    INET.IRX       1599018  143677   e2f6ef99f3b86dd270d03f661452ac67
    INETCTL.IRX    1599089   24861   34484377b5abdaa753040c0a711364e3
    LIBNET.IRX     1599102    6693   ba522bb7d8d80268ab590e474ad3f8e0
    MSIFRPC.IRX    1599106    8105   c396795711f3484d78789aa07f64bb60
    NETCNF.IRX     1599110   66253   2c56f50bbd868ed67c09d73339470cad
    PPP.IRX        1599143  102589   b3d319acddb66890050c00cdcf9776bb
    PPPOE.IRX      1599194   17305   a8a7f808971cc37569ae6d97feb92ec1
    SMAP.IRX       1599203   17089   3be9d2678eeeda31ae7fdbaaf8aae612

HOW TO PLAY ONLINE
- DNS: 45.7.228.197 (in the PS2 network settings, or in PCSX2)
- PCSX2: emulation speed must be 100%. Faster speeds break the online
  timeouts.
- PCSX2 on Windows: turn off receive offload, or packets may get dropped as
  "jumbo frames". In an admin Command Prompt/Windows Powershell, type the following in, 
  then reboot:
      netsh int udp set global uro=disabled
      netsh int tcp set global rsc=disabled
- Everyone in a lobby must be on v49.

KNOWN ISSUES:
- Account creation does not work and requires further investigation
- Other features reliant on accounts, such as leaderboards, also do not currently work
- Going from an online race to career mode to an exhibition mode race may cause
  the system to run out of memory
- Not every track has been thoroughly tested

WHAT'S IN v49
- Online mode switched back on in the Multiplayer menu
- Stable joining, hosting and leaving games
- 3-6 player races
- Max Players option when creating a game, and a Game Info box (Square)
- 60-second lobby countdown
- Memory fixes for long sessions and full fields
- Proper disconnect screens when leaving online play
