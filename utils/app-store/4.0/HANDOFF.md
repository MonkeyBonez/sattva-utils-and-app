# Sattvic 4.0: handoff for the App Store submission

December 28, 2026. Goes with the locked brief `sattvic-agent-brief-20261228.md`; where the two differ, the difference is listed under "Changes to the brief".

**Do not press Submit for Review until the owner says so.** The brief sets automatic release, so approval puts the app live.

## The app
| | |
|---|---|
| App Store ID | 6746705264 (live now as version 3.2, "Sattva") |
| Bundle ID | `Sne.LockScreenWidgetSample` (stays as is) |
| New version | 4.0, build 1 |
| Name under the icon | Sattvic |
| Needs | iPhone, iOS 18 or later. No iPad version |
| Release build | On the owner's Mac: Xcode > Window > Organizer > Archives > Sattvic 4.0 (December 28, 2026) |
| Encryption | None that needs declaring (already set in the app) |
| Purchases, accounts, ads, tracking | None. No sign-in needed for review |

The build is not uploaded yet. The owner signs in at Xcode > Settings > Accounts, then in Organizer picks Sattvic 4.0 > Distribute App > App Store Connect. If a second upload is ever needed, raise the build number first.

## What to enter
Text is in `store-text.md`.

- Name, subtitle, keywords, promotional text, categories: locked, copy exactly. All were counted and fit Apple's limits.
- What's New and Description: drafts. Use the owner's final versions if they supply them.
- Categories change from Lifestyle and Reference to Books and Education.
- App privacy: Data Not Collected. Leave the privacy and support links as they are.
- Screenshots: `screenshots/1-verse.png` to `9-private.png`, in number order, in the 6.9-inch iPhone slot (1320 x 2868). Apple allows 10. Skip `overview.png`, `options/` and `source/`.
- Header video: `header-video/header.mp4` (3840 x 1646). Search video: `header-video/search.mp4` (2880 x 1920). Both 24.6 seconds, 30 frames a second, and shown on iOS 27 and later only. These are not app previews; leave the app preview slot empty. The videos are not in git, so copy them from the Mac.
- No rating reset.
- Territories: all except China mainland. EU: non-trader, which the owner declares.
- Release: automatic after approval.

### Suggested notes for App Review
> Sattvic was called Sattva until this version; it is the same app with a new name and icon. No account is needed. To see guidance, tap the sparkles at the top right and choose Identify Emotion, Describe Feelings or Pick Color. To see a lesson's explanation, swipe left past its last verse. Everything runs on the device and nothing is collected.

## Only the owner can do or answer
1. Sign in to Apple and upload the build.
2. **Content rights.** Every verse comes from Swami Sivananda's *Bhagavadgita*, The Divine Life Society. The description credits it. Nothing in the project shows written permission, so do not tick "I have the rights" until the owner confirms it.
3. The EU non-trader declaration.
4. The age questionnaire. The app has no user-to-user content, web access, gambling or mature content. It offers reflection on feelings, not medical advice. The live version is rated 4+.
5. The localization pack. It is not on the owner's Mac (`~/workspace/research_notes/` does not exist there), so the 15 translations have not been seen or checked by the coding agent. The app itself is in English only.
6. The final OK to submit.

## Coding list from the brief
| Item | Result |
|---|---|
| Onboarding, dharma wheel, widget guide | Done. People updating see one page about the new name, once |
| Lesson order and weekly choice | Done. 122 lessons in a fixed, hand-picked order |
| iOS 17 | Not for 4.0. It needs changes to the scrolling and the Control Center button, and both search models rebuilt and rechecked |
| iPad | Not for 4.0. It runs, but the layout is only stretched. It would also need its own screenshots |
| App size | 118 MB installed, nearly all of it the two on-device search models. Halving them would save about 55 MB but changed the top result for about 1 search in 13 in a test of the first step. Left as is, at the owner's request |
| iPhone search | One entry, "Sattvic (Sattva): Bhagavad Gita", which opens this week's lesson. Found by "Gita" and "Sattva" |
| Siri and Shortcuts | "This Week's Lesson" and "Get Guidance". They also appear beside the app in iPhone search. Tested by tapping; not tested by voice |
| Other names for Siri | Gita, Bhagavad Gita, Sattva. Not tested by voice |
| Spare icon for a later test | The old Sattva icon is in the build as `AppIcon-Classic` |
| Accessibility labels on the store page | Do not declare any. Not tested from start to finish |

## Changes to the brief
- The brief asks for every lesson, chapter, word and verse in iPhone search. The owner chose one entry instead. Searching "Krishna" on the phone does not find the app; do not promise that it does.
- There is no "Today's Gita Verse" shortcut, because the app's verse is weekly.
- Featuring draft: "Sattvic is a daily-guidance product" should read "Sattvic offers weekly lessons and guidance". Mention localized listings only if the translations were entered.

## Suggested, waiting for the owner
- Keywords: swap `daily` for `sattva`. The verse and lesson are weekly, and people who know the old name can still find it. That makes 99 of 100 characters:
  `geeta,shloka,shlok,krishna,hindu,beginner,sattva,quote,anxiety,dharma,karma,reminder,wisdom,bhagwat`

## After submitting
Remind the owner to send the featuring nomination (text in the brief). Apple recommends at least three weeks' notice.
