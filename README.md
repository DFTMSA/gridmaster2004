# Grid Master 2004
## Gameplay
Complete tasks to unlock powerful relics and items. Heavily inspired by the 2025 Grid Master community event in *Old School Runescape*. 

![Grid Master 2004 board](figure.png)

### Standard OSRS leagues features:
* Running does not deplete energy
* Shops have infinite stock
* Option to buy noted items from shops
* 5x XP multiplier which can be increased further by completing tasks

### Other changes:
* Ardougne and Watchtower teleports are auto-unlocked
* Iban's blast and Mage Arena spells can be autocast
* Shield of Arrav has been changed slightly such that it can be completed in singleplayer
* Heroes' Quest has been changed slightly such that it can be completed in singleplayer
* Added common drop of nature talismans to moss giants
* Greatly increased chance of hitting the gem drop table when fighting shadow warriors
* Rare chance of getting uncut dragonstones from gem rocks, random mining gems, and gem stalls
* Fishing trawler games shortened to 5 minutes
* 4x clue scroll drop rate

## First time installation
Grid Master 2004 is based on the [Lost City project](https://github.com/LostCityRS) and can be installed the same way.

1. Install [Bun](https://github.com/oven-sh/bun/releases)

2. Clone the repository:

`git clone --recurse-submodules https://github.com/DFTMSA/gridmaster2004.git`

3. Make sure Bun is available on your `PATH` (the standard Bun installer normally configures this).

4. Run `localhost-server-update.bat` (Windows) or `./localhost-server-update.sh` (Linux/MacOS) once to install dependencies and set up the server. Choose 'Set up as a development world' if you want access to debug commands. This creates the server configuration at `Engine-TS/.env`, which the start script uses.

6. Run `localhost-server-start.bat` (Windows) or `./localhost-server-start.sh` (Linux/MacOS) to start the server.

7. Go to `http://localhost/rs2.cgi` (Windows/MacOS) or `http://localhost:8888/rs2.cgi` (Linux) in your web browser and start playing.

For subsequent sessions, run the start script and then start playing.


