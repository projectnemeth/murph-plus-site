# Murph+ guide

Everything Murph+ does on iPhone and Apple Watch, from your first workout to reading your history. Labels in **bold** are exactly what you'll see on screen.

Murph is a 1 mile run, 100 pull-ups, 200 push-ups, 300 air squats and another 1 mile run, traditionally in a 20 lb vest. Murph+ times all of it, keeps a log of every attempt, and predicts your time for other versions of the workout from your own pace.

## Before your first workout

Install Murph+ on your iPhone from the [App Store](https://apps.apple.com/app/murph/id6849665808). It's free and needs iOS 17 or later. If you have an Apple Watch (watchOS 10 or later), the watch app installs with it; you'll find it in the watch's app list.

Murph+ asks for two permissions for workouts, each at the moment it's needed:

- **Location**, the first time you tap **Begin** with **Outdoor** selected. It measures run distance. Choose **Indoor** and it's never used.
- **Apple Health**, when you start your first workout, so finished workouts are saved to Health and count toward your Activity rings. On Apple Watch, Health asks when you first open Murph+ there, and again after updating to version 1.2. Murph+ reads your heart rate, distance and calories during the workout and saves them with it, so allow everything on that sheet. Closing it turns off all of it, even what you allowed before; you can turn it back on in the same place as below.

You can change either later: `Settings → Privacy & Security → Location Services → Murph+` and `Settings → Health → Data Access & Devices → Murph+`. Murph+ keeps working without them; you just won't get distance or heart rate.

Two more only come up if you use the feature:

- **Live Activities**: the first time a workout shows on the Lock Screen, iOS asks there **Allow Live Activities from Murph+?** See [the Lock Screen](#on-the-lock-screen).
- **Photos**, to add a picture, only if you choose **Save Image** when [sharing a result image](#share-a-workout).

There's no account to create.

## Set up a workout

Everything starts on the **Start** tab.

1. **Workout.** Pick a template from the list. Four come with the app: **Full Murph (Straight Sets)**, **Full Murph (Cindy-Style, 20 Rounds)**, **Half Murph** and **Mini Murph**. The card underneath shows the rounds, total reps, run distance, and for partitioned workouts how many of each exercise you do per round.
2. **Run.** Choose **Outdoor** to measure distance with GPS, or **Indoor** for a treadmill or track. The line under the control tells you where GPS stands:
    - **GPS ready · the run distance is measured**: good to go.
    - **Acquiring GPS…**: still finding your position. Give it a moment outside with a clear view of the sky.
    - **Location access is off · the run distance isn't measured**: Murph+ doesn't have permission. Times are still recorded.
    - **Treadmill or track · the run distance isn't measured**: you picked Indoor.
    - **GPS starts when you begin**: Murph+ will ask for location when you tap Begin.
3. **Vest.** Turn on **Wearing a weighted vest** if you're wearing one and enter its weight. Leave the weight blank and it's recorded as 20 lbs.
4. Tap **Begin**.

If you chose Outdoor and GPS hasn't found you yet, an **Acquiring GPS** screen waits for a usable fix so your first run is measured from the start. Tap **Start anyway** to go without waiting; it also moves on by itself after 30 seconds.

## During the workout on iPhone

The live session screen always has one main button at the bottom, and it's always the next thing to do.

1. **Start run 1.** The clock starts and doesn't stop until you finish. Outdoors, the big number is your distance, with the elapsed time underneath.
2. **Finish run 1** when you're back.
3. **Round done** after each round. The screen shows which round you're on, how many are left, and the reps due this round. With straight sets there's one round, so you tap it once when all 300 squats are done.
4. **Finish run 2** when you're done with the second run.

You'll see **Logged to your history.** Tap **Done** to go back to the Start tab, or **Share result** to [send a picture of your time](#share-a-workout).

The screen stays awake for the whole workout.

**If you finish a run early.** Murph+ asks before it ends a run that looks too short, in case you tapped by mistake. When GPS says you've covered less than 95% of the run distance, it asks, for example, **Finish run 1 at 0.42 mi?** When it can't tell how far you've run (indoors, without location access, before GPS has a reading, or after the app was closed and reopened during the run), it always asks **Finish run 1?** Tap **Finish run 1** to end the run, or **Keep running** to carry on. Run 2 works the same way. Answer within 15 seconds and the run ends at the moment you first tapped, so the question doesn't cost you time.

**Tapping twice by accident.** A second tap on the main button within 2 seconds of the last step is ignored, so one round can't be logged twice. If your second tap lands on the question about ending a run, it doesn't count as an answer: the question stays until you tap again. On iPhone, the buttons at the bottom also ignore taps for a second after a question closes.

**Run distance buzz.** Outdoors, your Apple Watch buzzes when you've covered the run distance, and the screen shows **Run complete**. Your iPhone buzzes too while Murph+ is on screen. Tap **End Run** when you're done.

**Pause and resume.** Tap **Pause** under the main button. The clock stops and the main button is disabled until you tap **Resume**. Paused time isn't counted.

**Undo last round.** If you tapped **Round done** too early, tap **Undo last round**, below the round count. Each tap takes back one round, until there are none left, and it works while you're paused and after the app has been closed and reopened. If you're already on run 2, the button is in the middle of the screen, and Murph+ asks **Go back to the rounds?** first: run 2 starts over when you finish the last round again. Choose **Undo last round** to go back, or **Keep running**. You can't go back to run 1, or undo once the workout has ended.

**Abandon.** Tap **Abandon** at the top and confirm. The session stays in your history, flagged incomplete, with a note of where you stopped. If you haven't started run 1 yet, the button says **Cancel** instead and nothing is logged.

**If the app closes mid-workout.** Your progress is saved as you go. Next time you open Murph+ you'll see **Unfinished Murph**: tap **Resume** to carry on with the clock still correct, or **Abandon** to log it as incomplete. The clock keeps running while the app is closed, unless you had paused the workout, and the message shows the time so far.

### On the Lock Screen

When you start run 1 on your iPhone, the workout also appears on the Lock Screen as a Live Activity, so you can check it without unlocking. It shows:

- Where you are: **Run 1**, **Round 7 of 20** (or **Straight sets**), **Run 2** or **Complete**.
- The clock, which keeps running while the phone is locked. When you pause, it stops and says **Paused**.
- On an outdoor run, your distance so far, updated about every 0.05 miles. In the rounds, the reps for this round. Otherwise, the name of the template.

On iPhones with a Dynamic Island, the round and clock show there too while you use another app. On an iPhone with an always-on display, iOS hides the seconds while the screen is dimmed.

Tap it to open Murph+. There are no buttons on it, so nothing can be pressed in your pocket. Your final time stays for 15 minutes after you finish; an abandoned workout goes right away. Heart rate is never shown.

The first time, iOS asks **Allow Live Activities from Murph+?** on the Lock Screen. To turn it off or back on later, go to `Settings → Apps → Murph+ → Live Activities` (on iOS 17, `Settings → Murph+ → Live Activities`). Workouts record the same either way. If you turn it off during a workout and back on, it returns with your next workout.

Workouts you run from your Apple Watch can show there too, when your iPhone is on and in reach as you start. During the runs, that one shows the template's name instead of your distance. If it doesn't appear, your workout still records on the watch as usual.

## Using Apple Watch

The watch is the easiest way to run Murph: your hands are on a bar or the floor, and a round is one tap on your wrist.

1. Open Murph+ on the watch.
2. Pick a template, set **Vest** and its weight, and choose **Outdoor** or **Indoor**.
3. Tap **Start**. A 3-second countdown gives you time to get ready; tap **Cancel** to stop it. Outdoors, the watch may show **Acquiring GPS** first, with **Start anyway**.

During the workout, swipe up and down to move between pages:

- **Main page.** The button you'll use most: **End Run** during a run, **Round Done** during rounds. It also shows the round you're on, the reps for this round, your distance on runs and your heart rate.
- **Clock page.** Elapsed time in large type, with the same button.
- **Controls page.** **Pause** and **Resume**, **Undo last round** if you tapped Round Done too early, **Abandon** (your progress so far is kept) and the **Double tap** setting.
- **Now Playing**, to control your music.

**If you end a run early,** the watch asks first, just like the iPhone: **End run at 0.42 mi?**, or **End run?** when it doesn't know the distance, which is always the case indoors. Tap **End Run** or **Keep running**. A second press of the main button within 2 seconds is ignored here too, and if you answer less than a second after pressing **End Run**, the question comes back so you can answer it again.

**Undo last round** takes back one round per tap, as on iPhone. During the rounds and run 2, the button shows how many rounds are done, such as **7 / 20**. When a round is taken back, the count goes down and turns green for a moment, and the watch taps your wrist. If you're already on run 2, the watch asks **Go back to the rounds?** first.

**With your wrist down,** the clock keeps running. If the watch slows the dimmed screen to save power, the clock shows whole minutes, such as **3 min**, until you raise your wrist.

**Double tap.** On Apple Watch Series 9 or later, Ultra 2 or later, or SE 3, with watchOS 11 or later, you can tap your index finger and thumb together twice to press the main button without touching the screen. The first time you tap **Start**, Murph+ tells you **Double tap is on** and lets you choose **Keep it on** or **Turn it off**. To change it later, use the **Double tap** switch at the bottom of the setup screen, or at the bottom of the controls page during a workout. With the switch off, watchOS uses the gesture to scroll between pages instead; it never logs a round.

When you finish, the **Complete** screen shows your run splits, rounds and average heart rate, and **Personal best** if you set one. Tap **Done**.

**Your iPhone during a watch workout.** A large card at the top of the Start tab says **Running on Apple Watch**, with the run or round you're on and the clock. Tap **Follow along** to watch the clock, round and heart rate live, and tap the back arrow to return to the Start tab. The rest of the Start tab is grayed out until the watch workout ends, because you can't start a second workout on the phone while the watch has one running. History and Settings work as usual. If you pause on the watch, the card says **Paused on Apple Watch** and its clock stops.

If your iPhone hears nothing from the watch for about a minute, the card changes to **Can't reach Apple Watch** and shows the last round it knows about. The watch may still be recording. If the watch died or its workout is over, tap **Watch workout already over?** on the card, then **End workout**. The workout moves to History as stopped at the last step your iPhone received, and Begin comes back. If the watch is still recording after all, the workout comes back on the Start tab. The button only shows while your iPhone isn't hearing from the watch. If the watch was paused, the card still says **Paused on Apple Watch**, with the same button.

**Getting the workout onto your iPhone.** The watch sends the finished workout to your phone when they're connected. With Bluetooth on and the phone nearby, it usually arrives within a minute. If you were following along on the phone, **Share result** appears there once it has.

**If the watch app closes mid-workout,** opening it again shows **Workout in progress**: **Resume** to carry on, or **Discard**.

## Your history

The **History** tab lists every attempt, newest first, with its time, template and vest. A green bar means completed, yellow means abandoned.

At the top are **Personal best**, **Most recent** and **Attempts**. They're counted for one template with one vest setting at a time, so a Mini Murph never counts as your Full Murph record and a no-vest time is never compared against a vest time.

Switch to **Calendar** to see a month at a time. A filled dot is a completed attempt and a hollow ring is an abandoned one. Use the arrows to change month and tap a day with a dot to open that session.

If a watch workout never finished, for example because the watch died, and you didn't end it from the Start tab, History shows a note about it after 6 hours with **Move to history as abandoned**.

## Session details

Tap any session to open it. You'll see:

- **Total time** and **Reps**, with completed or abandoned and the vest weight.
- **Splits**: both runs, with distance and average heart rate when they were recorded.
- **Rounds**: how long each round took, with a bar so you can spot where you slowed down, and heart rate if you used Apple Watch.
- **Stopped at**, for an abandoned session.
- **Notes**: write how it felt, the weather, anything worth remembering.

Logged times can't be edited. That keeps your history an honest record. If a session was logged by mistake, tap **Delete session** at the bottom. This can't be undone.

## Share a workout

Open a session and tap **Share workout** near the bottom, or tap **Share result** when you finish. Choose what to send, check the preview, then tap **Share** to choose where it goes. The screen closes once it's shared. If you change your mind, tap **Close**.

- **Image**: a picture of your result for a message or a post, with your time, runs and rounds, reps, vest and the date. It says **Personal best** if you beat your earlier best for that template and vest setting. Heart rate, notes and location are never on it. If you choose **Save Image**, your iPhone may ask to let Murph+ add to your photos.
- **Text file**: the full workout for a coach or an AI app, including your notes. If the session has heart rate, **Include heart rate** adds it; it's off each time you open the screen.

An abandoned session has no image, only the text file.

## Predict another distance

On a session where you finished both runs, **Predict another distance** lets you pick any template and see a **Predicted time** for it, worked out from that session. Finish a Half Murph, for example, then pick a Full Murph to see how long the whole thing should take you.

Murph+ fits a line to how your seconds per rep grew as the reps piled up, so the prediction includes your own fatigue rather than assuming you hold your opening pace. Each run is predicted from your own pace on that run, using the distance you really ran if GPS measured it and it was more than 5% longer than the template's. A run that measures shorter counts as the template's distance, because GPS can start late or drop out. The note under the result tells you what it's based on:

- **Based on this session's fatigue curve.**: the full method, used when the session has enough rounds.
- **Based on this session's flat average pace**: used for straight sets, which have no round-by-round data to fit, or when the round times don't extend sensibly to the workout you picked.

The prediction assumes you wear the same vest as in that session. To predict a vested attempt, open a session where you wore the vest.

## Make your own template

On the Start tab, tap **New template**.

- **Name**: for example "Half Murph" or "Partner Murph".
- **Runs**: **Distance each**, the length of each of the two runs.
- **Total reps**: **Pull-ups**, **Push-ups** and **Squats** for the whole workout.
- **Partitioning**: **Rounds**. One round means straight sets. More rounds split the totals evenly, and the reps per round are worked out for you.

The editor tells you if the numbers don't work, for example if there are more rounds than reps or the reps don't divide evenly into the rounds. Change the rounds or the reps until the message goes, then tap **Save**.

To delete a template, select it on the Start tab and tap the trash icon next to **New template**. Past sessions keep all their details. You can't delete a template while a workout using it is running.

Templates sync to your Apple Watch, so the watch shows the same list.

## Settings

The **Settings** tab has:

- **About Murph**: who the workout is named for. **Read his story** and **Visit the foundation** open the LT Michael P. Murphy Memorial Scholarship Foundation's website.
- **Leave a tip**, if Murph+ has helped your training. Tips are optional, one-time and unlock nothing.
- **Apple Health**: what Murph+ saves to Health and reads from it, and where to change access.
- **Your data**: tap **Export history** to save every workout as a file. Choose **Spreadsheet** or **Complete file**, then tap **Export**.
- **Report a Problem**: describe what went wrong and send it by email or share it. You can see exactly what's included before you send it. It never includes your workout results or health data.
- Links to **Support** and the **Privacy Policy**.

## Your data and devices

Your templates and history are stored on your devices. If you're signed in to iCloud, they also sync through your own private iCloud account, so they show up on a new or replacement iPhone. Heart rate stays on your Apple Watch and iPhone and in Apple Health unless you include it in a file you export, and Murph+ never syncs it to iCloud.

Your history is yours to take with you. **Export history** in Settings saves all of it, and **Share workout** on a session shares just that one, as a picture or a text file. The file goes only where you send it.

Murph+ has no accounts, no ads and no tracking, and nothing is sent to the developer unless you send it yourself. The [privacy policy](/privacy/) has the details.

## FAQ

### Do I need an Apple Watch?

No. Everything works on iPhone alone. The watch adds one-tap rounds on your wrist, heart rate and double tap.

### Can I do Murph+ on a treadmill or a track?

Yes. Choose **Indoor**. Your run times are recorded; distance isn't measured.

### Why does Murph+ ask for my location?

Only to measure your run distance outdoors. It asks the first time you tap **Begin** with **Outdoor** selected. Only the total distance of each run is saved, never your route.

### Why isn't my workout on the Lock Screen?

Check `Settings → Apps → Murph+ → Live Activities` (on iOS 17, `Settings → Murph+ → Live Activities`). It appears once you start run 1. For a workout run from your Apple Watch, it appears only if your iPhone can be reached when you start; opening Murph+ on the iPhone during the workout can bring it up later, after your next step on the watch. If you swipe it away, it stays away for that workout, unless Murph+ closes and you go back to the workout.

### My GPS distance looks short or jumpy.

GPS needs a clear view of the sky. Wait for **GPS ready** before you tap Begin, and expect less accuracy between tall buildings or under heavy tree cover.

### I tapped Round done too early. Can I fix it?

Yes, until you finish run 2. On iPhone, tap **Undo last round** in the middle of the workout screen. On Apple Watch, swipe to the controls page and tap **Undo last round**. Each tap takes back one round, so you can go back several. From run 2, Murph+ asks first, because run 2 starts over.

### Why does Murph+ ask before it ends my run?

So a tap by mistake doesn't end it. It asks when the run is less than 95% of the distance in your template, or when it doesn't know the distance, which is always the case indoors. The time you take to answer isn't added to your run if you answer within 15 seconds.

### My Apple Watch logs rounds when I move my hand. How do I stop it?

That's double tap: two quick taps of your index finger and thumb press the main button. Turn off **Double tap** at the bottom of the watch app's setup screen, or at the bottom of the controls page during a workout. If a round was logged by mistake, tap **Undo last round** on the controls page. The switch only appears on watches that have double tap (Series 9 or later, Ultra 2 or later, or SE 3) with watchOS 11 or later.

### Can I log a workout I did without the app?

No. Sessions are only created by timing them live. That's what makes the times trustworthy.

### What's the difference between abandoning and deleting?

Abandoning ends a workout early and keeps it in your history, flagged incomplete. Deleting removes a session completely, for a session logged by mistake, and can't be undone.

### Why doesn't my personal best show my fastest time?

Personal bests are kept separately for each template and vest setting. A Half Murph can't be your Full Murph record, and a no-vest time doesn't count against a vest time.

### Why don't I see Predict another distance?

It only appears on sessions where you finished both runs, because the prediction needs your pace on each.

### My watch workout isn't on my iPhone.

Open Murph+ on both devices with Bluetooth on and the phone nearby; it usually arrives within a minute. If the watch was off or out of range for a long time, the phone may show the session as **Stopped**, which is the last point it heard from the watch.

### Does Murph+ count toward my Activity rings?

Yes. Finished workouts are saved to Apple Health from your iPhone or your Apple Watch, including ones you stop early, as long as Murph+ has Health access. When you finish a workout on either one, its last screen says **Saved to Apple Health** once it's there, or tells you if it couldn't be saved. If a watch workout wasn't fully saved, Murph+ tries again the next time you open it on the watch.

### Why does one Murph show up as three workouts in Fitness?

Because it is three: run 1 and run 2 are saved as **runs**, and the rounds between them as **Functional Strength Training**, each with its own time and calories, plus distance for the runs and, from Apple Watch, heart rate. If you stop early, Health gets the parts you did; a run 2 you stop within 30 seconds is left out. If the watch can't save the parts separately, for example because Murph+ may not write your health data, it saves one Cross Training workout instead. Workouts from before version 1.2 stay as they were saved.

### Do calories include my weighted vest?

On iPhone, yes. New workouts are estimated from your body weight in Apple Health plus the vest weight you entered (a blank weight counts as 20 lb). On Apple Watch, Apple calculates calories and Murph+ doesn't adjust them for the vest. If a watch workout shows no calories in Fitness, check that Murph+ may both read and write Active Energy and Resting Energy in `Settings → Health → Data Access & Devices → Murph+`. If Apple Health has no body weight, iPhone workouts are saved without calories.

### No heart rate or distance.

Check `Settings → Health → Data Access & Devices → Murph+` and `Settings → Privacy & Security → Location Services → Murph+`. For distance, the session must be set to **Outdoor**.

### Will I lose my history if I get a new iPhone?

Not if you're signed in to iCloud. Your templates and history sync through your private iCloud account and appear on the new phone. The heart rate shown in your Murph+ history doesn't move across, because Murph+ keeps it out of iCloud and backups. Heart rate that was saved to Apple Health stays with your Health data.

### How do I export all my workouts?

Go to **Settings → Export history** and choose a format:

- **Spreadsheet**: a CSV file with one row per workout. It opens in Numbers, Excel or Google Sheets.
- **Complete file**: a JSON file with every run, round, pause and note, for other apps and tools.

Tap **Export** and pick where to save or send it. The screen closes when that's done; tap **Close** to leave without exporting. Completed and abandoned sessions are included. Heart rate is left out unless you turn on **Include heart rate**, and the files don't hold calories or your route. If you're moving to another app, check what it can import first; there's no guarantee it will accept either file.

### Can I get feedback on a workout from an AI app?

Yes. Open the session in **History**, tap **Share workout**, choose **Text file**, then tap **Share** and send the file to the AI app you use, or save it and upload it there. It explains the workout and lists your runs, rounds, vest and notes, so you can ask things like "Where did I slow down?" Calories and your route aren't in the file, and heart rate is only there if you turn on **Include heart rate**. Whatever service you upload it to handles the file under its own terms.

### How do I delete all my data?

Delete the app from your iPhone and Apple Watch. To remove the iCloud copy too, go to `Settings → [your name] → iCloud → Manage Account Storage → Murph+ → Delete Data`. Workouts saved to Apple Health stay there until you delete them in the Health app. Files you've exported stay wherever you sent them.

### How do tips work? Can I get a refund?

Tips (`Settings → Leave a tip`) are optional one-time payments that say thanks; they don't unlock anything, and you can leave one as often as you like. Apple handles the payment. To ask for a refund, go to [reportaproblem.apple.com](https://reportaproblem.apple.com), sign in with your Apple Account, and choose the tip.

### Something's broken. How do I tell you?

In the app, go to **Settings → Report a Problem**, or email [support@murphplus.com](mailto:support@murphplus.com) with your iPhone and Apple Watch models, their software versions, and what you were doing when it happened.

### Is Murph+ a medical device?

No. Heart rate, distance and predicted times are estimates. Murph is a demanding workout, especially in a vest. Talk to a doctor before starting a new exercise program, and stop if you feel pain, dizziness or shortness of breath.
