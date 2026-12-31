# Mizfitt's Plugins

A custom Dalamud repository maintained by Mizfitt.

## No More Lala

Choose a local MCDF appearance for nearby Lalafell players and NPCs. Your own character is excluded. No appearance files are included. The plugin affects your local view and does not change other players’ characters on the server.

### Installation

Only published stable releases appear in the feed. If the list is empty, there is no public build yet.

1. Install and enable Penumbra, Glamourer and Customize+.
2. Open **/xlsettings → Experimental → Custom Plugin Repositories**. Add and enable the following URL, then save.

   `https://raw.githubusercontent.com/teknohe/Mizfitts-Plugins/main/repo.json`

3. Open **/xlplugins**, search for **No More Lala** and install it. Disable any development copy first.
4. Open **/nomorelala → Browse MCDF** and choose a trusted file. Use **Clear selection** to stop applying it. Removing a saved look leaves the source and local cache in place.

Dalamud checks this same feed for newer builds. Automatic installation depends on your update settings. Keep the repository enabled to receive updates.

### Compatibility and privacy

The first build targets Dalamud API 15. Temporary mappings are managed by the plugin. Unnamed NPC replacement relies on Penumbra internals tested on 1.7.2.1 and may break with updates. Some colours and emissives require an available matching reference character. Some body profiles and effects need additional local files. Only import files you trust. Imported files are cached in the plugin configuration directory. The plugin can search your local Penumbra mods for matching particle textures.

Unofficial third-party software. Square Enix [prohibits third-party tools](https://na.finalfantasyxiv.com/lodestone/topics/detail/36c4d699763603fadd2e61482b0c5d56cb2e4547). Use carries account risk.

Report problems through GitHub Issues with plugin versions and reproduction steps. Please omit character names, private files and unredacted logs.
