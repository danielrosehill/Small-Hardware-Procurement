# Voice note, 2026-12-29: small hardware procurement (cleaned)

Audio: [voice-note.mp3](voice-note.mp3). Unedited: [transcript-raw.txt](transcript-raw.txt).

## The frustration

This is my spec for a Claude Code plugin that I want to create. Here's the frustration I'm trying to solve through a collection of skills.

A few months ago my wife and I moved to a new apartment, and I've been doing a huge amount of DIY just to get things set up and mounted, especially childproofing, anchoring stuff to the walls, that kind of thing. One of the things I always wanted to do was organise our small hardware.

I picked up a 64-drawer parts bin, and I just ordered another one. At first I thought there was no way I'd even fill up 64. After a couple of weeks I was already out of drawers and doubling up on hardware. There are a lot of different parts. I've also done a lot of computer assembly and repair, so all the different sizes quickly add up.

The most annoying thing currently: the second 64-drawer bin came today, and one of the holes I drilled for the wall wobbled a bit, making the diameter 10 millimetres. So now I need to go to the hardware store to buy a wide nylon anchor, preferably a strong one, a DuoPower.

This is exactly what I'm trying to avoid. When you're trying to get work done and finish off a project, these trips to the hardware store are very disruptive. I love going to the hardware store, but I don't want to have to do it when I'm trying to get something finished before Ezra is finished daycare, which is why the hardware stuff is very stressful. We have to make sure that everything is properly cleaned, all screws are put back away, everything is done by the time he gets back. It's a time crunch.

So my objective has been to not run into this situation, which I've mostly succeeded at so far with my initial orders. But it's been a bit scattergun, and a big frustration I have is matching nuts and bolts. I ordered a couple of kits from AliExpress. I figured that would be the quickest way to make sure all sizes were covered. Maybe I've gone through some faster than others, but matching them is a real waste of time, and I don't have the patience to go through them.

## Gap finder

What I realised about small parts is that nobody can stock all of them. There are way too many permutations. But it's also easy to not have the specific things that you need. So here are a few different skills.

First, one connecting to my inventory system which says: check for gaps. I might have my stock up to date: I have M4, M5, M6 washers. And the skill there could say, "I'd recommend adding M8 and M10 to round out your stock." So that's a gap finder.

## One covering order

The second one is for when I'm placing an order. There's a big fastener distributor here called Galboreg; in the US it's wherever you'd go for this kind of stuff, McMaster-Carr. No one wants to order one size of washer at a time, at least I don't. I want to place one covering order every few months, giving myself all the different sizes and all the different types.

Looking at my collection: the reason I picked up the second parts bin is that I figured the first 64-drawer unit would cover the basics. Concrete screws, a few different nuts, a few different machine screws, self-drilling screws, self-tapping screws, rivnuts. That's mostly what's in there.

The second one I'm going to use for my audio thread adapters, to finally get those out of what they're in, and for my small computer screws, to get them out of this little box I'm looking at. Those are mostly very small: M3, M2, Chicago screws. That's already going to take up 12 of the new drawers.

I'm probably going to get a third, a fourth, a fifth and a sixth over the course of time. It's just that we don't have enough space at the moment; I'm constrained by how much wall space we have in our current rental. So for the moment I'm going to be trying to round out the collection with this second grid.

## Why it's confusing: thread, head, length

I have my machine screws by size, so this one is [M6, 130 millimetres; unclear].

I think the reason putting together a list of fasteners is so confusing is this. I use the metric system, so you can order by metric size: M6 machine screws, M6 self-tapping screws, in different materials. But that says nothing about the head, so you can also order by head type. And the head and the width say nothing about the length. If you add up all those permutations, that's where it gets super confusing. I'm never too sure, when I'm doing it myself, what's the best way to put together a buy list. That's where I'd like these skills to come in handy.

For example, let's say my current collection is organised by self-tapping screws by length. I have the really small stubby ones, which I'm short of at the moment, and the longer ones. Now, do I want to have a drawer of M8 or M10 self-tapping screws in a couple of lengths, big chunky ones? I'm not sure exactly what the answer to that question is.

## Needs-based parts list

So what I'd probably like, in terms of skills: let's say I narrate my current hardware frustrations. "I'm always short of those washers. I think they're M5. Here's the outer diameter. Tell me what those are. I want some of those, and a few sizes of matching bolts for those. Number two, I want to have a few hex head machine screws for heavy fixture mounting. Give me a few sizes of those." So that's a needs-based parts list.

## Stock check from photographs

Here's the other idea I have for a hardware procurement skill. I have my parts drawers labelled, for example "machine screw [M6 to 130 millimetres; unclear]". It's a printed label, machine-readable.

To make this more efficient, I could every few months take photos of every drawer, 100 or 200 photographs, whatever it is, and upload those to a Google Photos album. Then the skill could look at the latest stock level estimate, see what's short, add those to a purchase list, and give me a list. As for the format, probably the most useful thing for me would be a PDF with the part needed, meaning machine screw, 30 millimetres, and a suggested quantity.

The other one could be writing back an estimated quantity level to the inventory system. Let's say it goes through those photographs and counts. I know there are specific models for counting; I'm not sure this is a justified use case. Looking at the tacks here, is that 200, 300? Very hard to tell by eye. So just a ballpark estimate. But writing those back to the inventory would be great, so the data isn't just ephemeral. It gets written back to the inventory system so that we have a stock level, and maybe it even suggests a par level as well. But that's more advanced stuff.

## The list in my hand

Let's say I'm going to a fastener distributor and I walk in the door, or I go to my local hardware store. I don't want to make three or four visits: "Oh, I forgot that. Oh wait, I need some of these too." I want to come with a single prepared list in my hand, a piece of paper. If it's enough stuff and a salesperson can help pick the order, brilliant. If not, self-service.

Either way, the more organised the list, the better. If the buy list is screws in different sizes, put those in one section, then put the washers in one section, so that if I'm physically walking through a hardware store everything is easy for me to see. Okay, I need 20 of these, 20 of these.

## Summary

In summary, skills for hardware purchasing and inventory management for small parts, fasteners and the like:

- Taking a description of your projects or your stock levels and coming up with a buy list in PDF, maybe also one for doing that in CSV.
- Checking against your inventory system for what's missing in your collection.
- Creating a buy list according to different things: thread size, head type, fastener length.
- Processing a batch of photographs, estimating a fill level, and creating a buy list based upon what appears to be low-end stock, or even empty drawers for that matter.

And I think that's the collection of skills.

## Corrections

| Raw transcript | Here | Basis |
|---|---|---|
| Galboreg (left as is) | Galboreg | Confirmed: Galboreg Ltd, Rishon LeZion |
| McCormick master | McMaster-Carr | US fastener supplier; context |
| Duo power | DuoPower | fischer's nylon plug |
| a bilus | a buy list | Context |
| looking at the tax here | looking at the tacks here | Context |
| goes through those photographs and accounts | and counts | Context |
| 66130 millimeters; 66 to 130 millimeters | Marked unclear | Probably an M6 label; exact range not certain |
| before Ezra ... and before | "and" dropped | False start |
