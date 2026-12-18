# Continuous profiling

A profile shows **where an application spends its CPU time**, as a flame graph. Argus takes one all the time, so when an application got slower you can open the period and see which functions use the CPU, and compare it with the hour before or with another version.

Open an application and choose **Profile** (the button appears once the application has sent one).

## Turning it on

Nothing to set up. The **Node.js** SDK (0.7.0 and newer) and the **Python** SDK (0.5.0 and newer) profile by themselves, starting about a minute after the application starts. Update the package and restart the application. Other languages (.NET, Java, PHP, Go) do not send profiles yet.

To turn it off: `ARGUS_PROFILING=off` (or `profiling: false` in `start()`). `ARGUS_PROFILING_INTERVAL_MS` changes how often a profile is taken (at least 30000, default 60000).

## What is collected

Every minute the SDK samples the process for 10 seconds, about 100 times a second (Node.js: the V8 profiler; Python: a sampler thread). That is well under 1% of one CPU core. It folds the samples into call stacks (function name, file and line) and sends one small compressed document to Argus. No variable values, arguments, request data or source code is sent, only the names of the functions on the stack and where they are defined. File paths are shortened to the project folder, or to the last two folders for code outside it.

- **Node.js** counts only time the application was running JavaScript or native code; idle time is left out.
- **Python** counts only threads that are running on a CPU at that moment (read from `/proc` on Linux), so waiting for the network or a lock is not shown as CPU. On other systems every thread is counted unless it is plainly waiting.

Profiles are kept for **7 days** and are per workspace.

## The Profile page

- **The flame graph.** Each box is a function; its width is the share of samples that had it in the call stack, the function that called it is the box above. Click a box to zoom in, click the top box (or **Reset zoom**) to zoom out. **Find** highlights functions by name. Hover for the numbers.
- **Functions using the most CPU** lists the functions that used the CPU themselves, and how much of it including what they call.
- **Period:** 15 minutes to 7 days. **Instance** and **Version** limit it to one process or one release.
- **Compare with** the period before (the same length), or with all versions (choose a version first). The graph turns red where a function takes a bigger share of the CPU than before and blue where it takes a smaller share, and the table shows the change. It compares shares of the samples, so a quieter or busier period does not colour everything.

## Limits

CPU only: no memory, lock or wall-clock profiles. Node.js and Python only. A function that shows up for a short moment in a minute can be missed, as with any sampling profiler: the picture is statistical and is best for the code that really uses the CPU. A box narrower than about a thousandth of the samples is folded into "(other)". Where code runs in many workers or processes, each sends its own profiles and they are merged.
