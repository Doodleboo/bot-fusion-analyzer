# Fusion Analyzer

Discord bot, provides feedback on custom sprites for the game [Pokémon Infinite Fusion](https://infinitefusion.fandom.com/wiki/Pok%C3%A9mon_Infinite_Fusion_Wiki).

# Credits

- **Aegide** as the original creator of the Fusion Bot
- **Doodledoo** is the creator of this fork and added features
- **Greystorm** for giving permission to use various utilities from spritebot
- **NullnNow** contributed with the transparent color count feature

# Changelog
## Version 2.8
- Additional check in the gallery analysis to ensure fusions are submitted in the correct order
- Improved base handler notification system for custom bases in spritework
- Internal sprite manager command to make the collection of collab credits easier for us to handle
- Fix: previously, it didn't matter if the dot in the gallery message was something else (so, writing 472o371 would be fine)
- Fix: Zigzag galposts will still get a good emoji as reaction even if the analysis is controversial
- Fix: updating some Tutorial Mode sections to account for ?tag summons not being a thing anymore
- Fix: Egg alt letters in filenames are now correctly parsed (the format is 123a_egg.png)

## Version 2.7
- **Retry analysis:** Did you misspell a Pokemon name, or forget to put the IDs? Just edit your gallery message and press that retry button.
- Zigzag gallery posts will now also get some emoji love
- Spriters who have opted out of the Spritework automatic analysis can now still choose to have the 18 hours timestamp show up
- A warning for multiple images in the same gallery post, as the bot we use to harvest them for the game can miss sprites in that scenario.

## Version 2.6
- New opt-out message after the Spritework analysis that shows the **time a sprite can be posted to the gallery** (which is now 18 hours after Spritework in all cases)
- The **amount of transparent colors** is now counted and displayed separately, as previously they weren't being counted at all (thanks NullnNow!)
- Fusion Bot will not only be reacting **emojis** to gallery posts with issues, it will react to every post. There's a list of positive emojis from which it will pull from, and some easter eggs that show up with fusions featuring specific Pokemon.
- Added lots of new typos so that Fusion Bot recognizes certain Pokémon names in the gallery even if they're misspelled
- The filename letter checks as part of the gallery analysis introduced in version 2.5 are disabled as the current implementation had some issues. It will be replaced with an alternative in the future.
- Autogen sheets have been updated and now all current PIF Pokemon (up to Dragalge) fusions will show an autogen
- Fix: Avoid analyzing assets gallery posts that get deleted by Yanmega

## Version 2.5
- Really beefy **Gallery analysis overhaul** with specific gallery checks. These include:
  * Ensuring that the **correct Pokémon names** appear in the gallery message. Made to prevent misnumbered fusions.
  * **Ensuring that people don't send several different fusions in the same gallery message**, as this has the risk of some sprites not making it to the game.
  * **Correct gallery checks:** fusions and triples go to Sprite Gallery, custom bases and eggs go to Assets Gallery.
  * **Alt letter checks**. The short of it is that if you upload several variations of the same fusion or base, the first one should have no letter, and the subsequent ones should have letters from a, b, c... In this order and not skipping letters. A bunch of logic was added to ensure this is the case.
- **Ping analysis:** if you simply ping the bot, it will analyze any sprites attached to that message
- If the filename is correct, it will now show the letter (if there's any) in the title. For instance, **Valid: 1.1b**
- The analysis embed now looks slightly different in order to allow for more dynamic stuff in the future
- Automatic analysis will not happen if the post has certain tags, to avoid unwanted analysis on Non-IF or trainer cards
- Some big internal changes to organize the current modules in distinct packages
- Fix: archived threads weren't being fetched properly in spriter applications
- Fix: ignore attachments that aren't images

## Version 2.4
- **Intentional transparency**: by adding this keyword to gallery posts, Fusion Bot won't reject a sprite that has semi transparent pixels
- Support for the new egg sprite filename format (it's now 123_egg.png)
- Tutorial Mode improvements and new sections
- Basic AI detection and warnings

## Version 2.3
- **Automatic analysis in #spritework.** There's an option to opt out of it.
- **Tutorial Mode** with some information on Fusion Bot messages! Non-spriters will get a prompt for it with their automatic analysis. Other way to use it is through the /help command.
- More understandable issues for certain issues such as half pixels and semi transparency
- Fix: pixels with "color" but full transparency now won't count towards half pixels
- Fix: Necrozma body autogens are now hidden as it turns out the sheets show Ultra Necrozma instead

## Version 2.2
- **Autogens are back!** Analyzed fusions will have the corresponding autogen sprite in the analysis embed
- **Triple** fusion and **Egg** sprite support
- Detect other image formats "disguised" as PNGs

## Version 2.1
- New Hoenn dex numbers
- **Spriter application checks:** it will do an auto-analysis of the 3 sprites and check if their spritework threads have been created over a day ago
- **Misnumbered IDs:** when a gallery posts has a misnumbered ID between message and filename, the gallery message will be deleted and sent to the user to be able to fix and repost it
- **Zigzag** posts in the galleries will now be analyzed
- It will now detect when there's no half pixels but it doesn't adhere to the grid

## Version 2.0
- **Similarity score** now works with **indexed mode** sprites (previously it was always 0)
- **Pokemon names** are now displayed when the dex IDs are valid
- **Similar command**: it will return a text list with at most 20 pairs of similar colors that could be merged into a single shade.
- **Assets gallery support** for custom bases, which will also display their pokemon name in the analysis.
- **High similarity warnings** and different similarity and color count restrictions, depending on if it's a fusion or custom base.
- Fix: the bot won't flip out when a single message has multiple different fusion with their IDs in the message

# Privacy Policy

Here is a complete list of information that Fusion Bot stores based on user engagement with it:
- By triggering the Fusion Bot analysis or commands, a small log is printed to console indicating the specific action that was used, for debugging purposes, and a small excerpt of the message content.
- By explictly opting in or out of specific opt-in or opt-out features, the user ID, also called snowflafe, is stored on a file. This user ID is public and only stored to identify which users have opted out of specific features, or conversely, have opted into them.

Fusion Bot does *not* store any of the following information:
- User information other than public user IDs
- Spriter-made images, or any images that are analyzed through the bot
