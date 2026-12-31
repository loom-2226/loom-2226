# A2 recovery

The initial run reached 2225 with 1,815 mine starts. The operating system killed the process during the checkpoint. The last logged peak was 1,384,044 KiB. The kernel logged 1,404,696 KiB of anonymous resident memory at the kill. The previous complete checkpoint was 2200.

The restart from 2200 streamed more histories separately, leaving mutable state and references in the core checkpoint. It saved 2225 and reached 2226 with 1,817 starts. The final report exceeded available memory. The peak recorded for the 2225 checkpoint was 1,284,764 KiB and anonymous resident memory at the kill was 1,437,216 KiB. These are samples, not a measurement of exact peak allocations by object. Both events occurred while a large accumulated campaign was resident. No system setting changed.

The final restart read the completed 2225 checkpoint and streamed report JSON directly to disk. The saved campaign contains all years. The project counts in runs/A2/progress_yearly.csv match the original through 2225 (200 rows) and the first restart through 2226 (201 rows). No complete earlier output exists for a full ordered comparison. The final row and summary peak describe the successful process. Earlier rows include samples inherited from earlier processes. Wall time excludes work discarded on restart.

A2_ files are from the original attempt. resume_A2_ files are from the first restart. Private checkpoint payloads are excluded from Git.
