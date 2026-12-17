# Archive and retention

**Admin → Archive and retention** (owners and admins) keeps a copy of your workspace's data in a bucket you own and lets you decide when it moves to a cheaper tier or is deleted. It works with **Amazon S3 and compatible services** (MinIO, Cloudflare R2, Wasabi, Backblaze B2), **Google Cloud Storage** and **Azure Blob Storage**.

This is a copy and archive that you own. Argus's live pages still read Argus's stores (or your own Victoria stores, see [Security and privacy](../security-and-privacy.md)).

## Connect a bucket

Enter the bucket, region and credentials. The page lists the permissions needed (least privilege; no permission to delete your data is needed, because deletion is done by the bucket's own lifecycle engine) and shows the policy text. Argus tests the bucket by writing, reading and deleting a small file, listing, and reading and writing the lifecycle rules, and saves nothing unless that works. Credentials are stored encrypted and never shown again. Use a **folder** to give Argus its own part of the bucket: it writes and manages only that folder.

Choose what is copied: logs, error lines (kept apart so they can be kept longer), traces, metrics, the audit log, and incidents with their timelines. Copying starts with the last full hour and runs an hour at a time; the page shows how far each kind has got and any problem. Folders are split by environment and by application or server.

## Retention rules

A rule covers one kind of data, and optionally one environment, application or server. It says after how many days data moves to the **cooler tier**, to the **archive tier**, and is **deleted** (0 means never), counted from when it was stored, or puts it on **hold**. Where several rules fit, the most specific wins. A **legal hold** switch stops every rule deleting anything.

- **Preview** shows how many objects and bytes would move or be deleted if the rules applied today.
- Argus compiles the rules to one bucket rule per folder and writes them to the bucket's lifecycle settings. It never deletes objects itself. Rules follow the folders that exist; a new folder is picked up within the hour.
- If someone changes the rules in the bucket, the page shows exactly what changed and Argus leaves them alone until you press **Put Argus's rules back**. Rules for other folders of the same bucket are never touched.
- The services have minimum times (for example S3 needs 30 days before the cooler tier). The form tells you what yours allows.

Every change is in the audit log.

## Look in the archive

List a day's objects, download one (a short-lived link straight from your bucket), or search the copied lines of up to 14 days. Files are read from your bucket and not kept. An object in the archive tier has to be restored first; the page says how long that takes (S3 3 to 5 hours, or 5 to 12 for the cheaper retrieval; Azure up to 15 hours; Google's archive class is readable at once).

## Limits

The legal hold works through the bucket rules, so it does not protect data from someone deleting objects by hand. Google Cloud Storage and Azure Blob were tested against simulations of their APIs, not the real services; tell us what you see. Azure needs an app registration to set lifecycle policies, because they live on the storage account.
