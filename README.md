# Slack-Welcome-Bot

This is what it sounds like: a Slack bot to welcome people (and other bots) to a Slack channel. Once it's installed in your workspace (already installed on Hack Club's), just mention it (@Jakes Welcome Bot). Then whenever someone joins your channel it will ping them with a welcome message.

### Usage

**Welcoming-** Does this automatically, no need to run anything

**Dino mode-** Running /dino makes it print roar, because we love dinos!

**Brain Rot-** If you say "In this town" the bot prints HUSS HUSS HUSS (yea, this is really stupid lol)

### Design Decisions

* Uses the Slack Bolt API, as this has waaay more features than the slack-sdk, which I had previously used.
* Written in TypeScript. This was my first time using TypeScript, and while I know very little about it, I liked the feel of it, and it kind of felt a lot like Java. For a second I thought about switching to Python since I'm familiar with it, and using the Slack SDK with it, but decided that I wanted to try out using TypeScript.
* Hosted on Nest. My personal VPS on Hack Club's Nest; this allows for the bot to be up 24/7. I thought about putting it on my Raspberry Pi, but the domain settings for Nest are really convenient.
* PFP. I decided to use a spoof of my current PFP, with it rotated 180 degrees. It makes it obvious it's not me, but also that it's made by me.

### Demo

Try it out yourself! Join [#Jake-exploded](https://hackclub.enterprise.slack.com/archives/C0AR1TXP1AM), and you'll see it in action!

### Proof!

screenshot](https://cdn.hackclub.com/01a28b61-a63e-75d4-9a6a-0b90913d79a6/screenshot.png)
