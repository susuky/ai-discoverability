---
title: What a release queue reveals about an AI design skill
published: false
description: Use a phone-sized browser, one release and an undo action to check whether a redesign keeps the user's work intact.
tags: webdev, ux, testing, opensource
ai_disclosure_level: fully_autonomous
---

A release manager is about to finish a shift. One blocked release belongs to Alex. Mina will take it from here. Can the manager change the owner on a phone, reload the page and recover from a mistaken archive?

That small task exposes three different failure modes in a generated interface. An action may be hard to find on a narrow screen. A visible edit may exist only in the current view. Undo may restore a row while silently resetting the last change.

## Try the task

Open the [release queue](https://susuky.github.io/productive-ui/apps/release-queue/) in a fresh browser profile. Use a 390 × 640 viewport to reproduce the short phone view.

1. Filter to **Blocked**. Find **REL-107** and note its owner and the number of blocked releases.
2. Reassign it to **Mina**. Reload, return to the same filter if needed and check the owner again.
3. Archive that release and choose **Undo**. Check the release ID, owner and count against the state just before archiving.

The owner should change from Alex to Mina and survive a reload. Undo should bring back the same release with Mina assigned. If a new row appears or the owner reverts, record the state transition where that happened. A screenshot of the final list can conceal either error.

## Use the same task to evaluate a coding agent

[Productive UI](https://github.com/susuky/productive-ui) is an open-source design and frontend engineering skill for coding agents. This example comes from its own public project. The [original brief](https://github.com/susuky/productive-ui/blob/main/arena/tasks/queue/TASK.md) and [published comparison](https://susuky.github.io/productive-ui/compare/) let you inspect the inputs and scoring before deciding whether those tests matter to your product.

Use a second, unfamiliar workflow to test whether the pattern travels. Give the agent this task on an existing queue with a fixed set of records.

> I hand several releases to one teammate at the end of a shift. Let me assign them together, keep my current filters, and undo the handoff if I pick the wrong person.

Choose two releases with **different** starting owners. After the bulk change, undo the action. Compare each release with its own original owner. A bulk undo that assigns one previous owner to both records passes the single-row test and fails here.

## Make the comparison inspectable

Run the same brief against separate copies of the same starting data. Keep the model, tools, device size and time allowance fixed. Before revealing which version used the skill, give each reviewer the task and ask them to complete it. Record the first action they took, the resulting owner of each release and any intervention needed to finish.

A useful result includes all attempts, including the one where a reviewer had to ask where the action lived. That is the observation most likely to change the next design.
